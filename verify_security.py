
import os
import django
from django.test import Client
from django.contrib.auth.models import User
# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'diagnosis_project.settings')
django.setup()

from diagnosis_app.models import DiagnosisCase, UserProfile

def verify():
    client = Client()
    
    # 1. Access without login
    print("Test 1: Access without login...")
    urls = ['/dashboard/', '/doctor/dashboard/', '/admin/dashboard/', '/result/1/']
    for url in urls:
        response = client.get(url)
        if response.status_code == 302:
            print(f"  [PASS] {url} redirects to login.")
        else:
            print(f"  [FAIL] {url} returned {response.status_code}.")

    # 2. Setup test users
    admin_user, _ = User.objects.get_or_create(username='test_admin')
    admin_user.set_password('pass')
    admin_user.save()
    if not hasattr(admin_user, 'userprofile'):
        UserProfile.objects.create(user=admin_user, role='ADMIN')
    else:
        admin_user.userprofile.role = 'ADMIN'
        admin_user.userprofile.save()

    doctor_a, _ = User.objects.get_or_create(username='test_doctor_a')
    doctor_a.set_password('pass')
    doctor_a.save()
    if not hasattr(doctor_a, 'userprofile'):
        UserProfile.objects.create(user=doctor_a, role='DOCTOR')
    else:
        doctor_a.userprofile.role = 'DOCTOR'
        doctor_a.userprofile.save()

    doctor_b, _ = User.objects.get_or_create(username='test_doctor_b')
    doctor_b.set_password('pass')
    doctor_b.save()
    if not hasattr(doctor_b, 'userprofile'):
        UserProfile.objects.create(user=doctor_b, role='DOCTOR')
    else:
        doctor_b.userprofile.role = 'DOCTOR'
        doctor_b.userprofile.save()

    # Create a case for Doctor B
    case_b = DiagnosisCase.objects.create(
        doctor=doctor_b,
        patient_name="Test Patient",
        patient_age=30,
        patient_gender='M',
        disease_type='DIABETES',
        input_data={}
    )

    # 3. Test Doctor A accessing Admin page
    print("\nTest 2: Doctor accessing Admin page...")
    client.login(username='test_doctor_a', password='pass')
    response = client.get('/admin/dashboard/')
    if response.status_code in [403, 302]: # 302 is because of decorator redirect to login if role fails
        print(f"  [PASS] Doctor denied access to Admin dashboard (Status: {response.status_code})")
    else:
        print(f"  [FAIL] Doctor accessed Admin dashboard (Status: {response.status_code})")

    # 4. Test Doctor A accessing Doctor B's case (IDOR)
    print("\nTest 3: Doctor accessing another's case (IDOR)...")
    url = f'/result/{case_b.id}/'
    response = client.get(url)
    if response.status_code == 404:
        print(f"  [PASS] Doctor A denied access to Doctor B's case (404).")
    else:
        print(f"  [FAIL] Doctor A accessed Doctor B's case (Status: {response.status_code}).")

    # 5. Admin access check
    print("\nTest 4: Admin full access check...")
    client.login(username='test_admin', password='pass')
    response = client.get(url)
    if response.status_code == 200:
        print(f"  [PASS] Admin can access any case result.")
    else:
        print(f"  [FAIL] Admin cannot access case result (Status: {response.status_code}).")

    # Cleanup
    case_b.delete()
    # User.objects.filter(username__startswith='test_').delete()

if __name__ == "__main__":
    verify()
