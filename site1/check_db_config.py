import os
import django
from django.conf import settings

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'site1.settings')
django.setup()

def check_db():
    db_settings = settings.DATABASES['default']
    print(f"Current Database Engine: {db_settings['ENGINE']}")
    print(f"Current Database Name: {db_settings['NAME']}")
    print(f"Current Database Host: {db_settings['HOST']}")
    
    from django.db import connection
    print(f"Connected to: {connection.settings_dict['NAME']}")

if __name__ == '__main__':
    check_db()
