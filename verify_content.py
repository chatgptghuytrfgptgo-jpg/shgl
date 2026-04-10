import os
import django
from django.test import Client

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'diagnosis_project.settings')
django.setup()

from django.contrib.auth.models import User

def test_content():
    c = Client()
    try:
        admin = User.objects.get(username='omar')
    except User.DoesNotExist:
        admin = User.objects.filter(is_superuser=True).first()
        
    if not admin:
        print("No superuser found.")
        return

    c.force_login(admin)
    
    url = '/admin_manage/cases/'
    response = c.get(url)
    print(f"URL: {url} - Status: {response.status_code}")
    if response.status_code == 200:
        content = response.content.decode('utf-8')
        print(f"Name '{admin.username}' found in page: {admin.username in content}")
        print(f"Cases Table Found: {'<table' in content}")
    else:
        print(f"Failed to load page. Status: {response.status_code}")

if __name__ == '__main__':
    test_content()
