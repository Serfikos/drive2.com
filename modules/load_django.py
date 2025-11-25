import os
import sys
import django

def setup_django():
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if project_root not in sys.path:
        sys.path.append(project_root)

    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'drive2.settings')
    
    django.setup()