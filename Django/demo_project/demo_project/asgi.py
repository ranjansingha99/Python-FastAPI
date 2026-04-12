"""
ASGI config for demo_project project.
Used for async applications like websockets.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'demo_project.settings')

application = get_asgi_application()
