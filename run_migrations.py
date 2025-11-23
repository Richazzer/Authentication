import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'authentication.settings')
django.setup()

from django.core.management import call_command

print("Running migrations...")
call_command('migrate', verbosity=2)
print("Migrations completed!")
