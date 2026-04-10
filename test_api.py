
import os
import django
import sys

# Add the project directory to sys.path
sys.path.append('d:\\Medical-Diagnosis-AI')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'diagnosis_project.settings')
django.setup()

from diagnosis_app.models import Notification, User
from django.test import RequestFactory
from diagnosis_app.views import get_notifications

# Create a mock request
factory = RequestFactory()
user = User.objects.filter(is_superuser=True).first() or User.objects.first()
request = factory.get('/api/notifications/')
request.user = user

try:
    response = get_notifications(request)
    print(f"Status Code: {response.status_code}")
    print(f"Content: {response.content.decode('utf-8')}")
except Exception as e:
    import traceback
    print(f"Error: {e}")
    print(traceback.format_exc())
