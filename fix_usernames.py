import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'diagnosis_project.settings')
django.setup()

from django.contrib.auth.models import User

def fix_usernames():
    users_to_fix = User.objects.filter(username__contains=' ')
    print(f"Found {users_to_fix.count()} users with spaces in their usernames.")
    
    for user in users_to_fix:
        old_username = user.username
        new_username = old_username.replace(' ', '_')
        
        # Check if the new username already exists
        if User.objects.filter(username=new_username).exists():
            print(f"Skipping {old_username}: {new_username} already exists.")
            continue
            
        user.username = new_username
        user.save()
        print(f"Updated: '{old_username}' -> '{new_username}'")

if __name__ == "__main__":
    fix_usernames()
