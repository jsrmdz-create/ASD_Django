import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'student_information_system.settings')

import django

django.setup()

from django.core.management import call_command
from django.db import connection


tables = set(connection.introspection.table_names())
if 'teachers_teacher' not in tables and 'django_migrations' in tables:
    # Earlier deployments recorded these migrations while a router skipped their DDL.
    with connection.cursor() as cursor:
        cursor.execute("DELETE FROM django_migrations WHERE app = %s", ['teachers'])

call_command('migrate', interactive=False)
