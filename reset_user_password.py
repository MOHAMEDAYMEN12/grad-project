import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User

# Change username and new password here
username = 'Hambozoo'
new_password = 'newpassword123'

try:
    user = User.objects.get(username=username)
    user.set_password(new_password)
    user.save()
    print(f"✅ Password for '{username}' has been reset to: {new_password}")
except User.DoesNotExist:
    print(f"❌ User '{username}' not found!")
