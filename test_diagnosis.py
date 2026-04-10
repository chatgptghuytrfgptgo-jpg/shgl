import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "diagnosis_project.settings")
django.setup()

from django.test import Client
from django.contrib.auth.models import User
from diagnosis_app.models import UserProfile

client = Client()

# Create a doctor user
user, created = User.objects.get_or_create(username='test_doctor')
if created:
    user.set_password('password')
    user.save()
    
# profile is auto-created, update it
profile = user.userprofile
profile.role = 'DOCTOR'
profile.approval_status = 'APPROVED'
profile.diagnosis_permissions = ['DIABETES', 'HEART', 'KIDNEY']
profile.save()

client.login(username='test_doctor', password='password')

# GET request
response = client.get('/diagnosis/')
print(f"GET /diagnosis/ status_code: {response.status_code}")
if response.status_code != 200:
    print(response.content.decode('utf-8'))

# POST request (Select DIABETES)
response = client.post('/diagnosis/', {'disease_type': 'DIABETES'})
print(f"POST /diagnosis/ status_code: {response.status_code}")
if response.status_code != 200:
    print(response.content.decode('utf-8'))
