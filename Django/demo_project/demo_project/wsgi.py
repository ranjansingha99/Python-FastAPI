"""
WSGI config for demo_project project.
Used for traditional synchronous deployment (like Gunicorn).
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'demo_project.settings')

application = get_wsgi_application()
