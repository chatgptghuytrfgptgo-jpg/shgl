import os
import django
import sys

sys.path.append(os.getcwd())
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'diagnosis_project.settings')
django.setup()

from django.test import Client
from django.contrib.auth.models import User
from django.urls import reverse

c = Client()
admin = User.objects.filter(userprofile__role='ADMIN').first()
if not admin:
    print("No admin user found")
    sys.exit(1)

c.force_login(admin)
print(f"Logged in as admin: {admin.username}")

# Test Case List
print("\n--- Testing admin_case_list ---")
url = reverse('admin_case_list')
response = c.get(url)
print(f"Status: {response.status_code}")
if response.status_code == 500:
    print("Error 500 detected!")
    # In a real shell we can't easily see the traceback unless we use a specialized client
    # but we can try to find what broke it by inspecting the response content if it has debug info
    # or just use our knowledge.

# Test Doctor Reassign
doctor = User.objects.filter(userprofile__role='DOCTOR').first()
if doctor:
    print(f"\n--- Testing admin_doctor_reassign for doctor: {doctor.username} (ID: {doctor.id}) ---")
    url = reverse('admin_doctor_reassign', args=[doctor.id])
    response = c.get(url)
    print(f"Status: {response.status_code}")
else:
    print("No doctor found")
