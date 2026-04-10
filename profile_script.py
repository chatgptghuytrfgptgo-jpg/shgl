import os
import django
import sys

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'diagnosis_project.settings')
django.setup()

import time
import cProfile
from django.contrib.auth.models import User

def test_speed():
    # Append timestamp to username to ensure it is unique
    User.objects.create_user(f'speed_test_user_{int(time.time())}', 'test3@test.com', 'password123')

print('Starting profiler...')
cProfile.run('test_speed()', sort='cumtime')
