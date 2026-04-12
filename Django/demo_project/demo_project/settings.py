"""
Django settings for demo_project project.

This is the brain of the Django project. We configure databases, security, 
installed applications, and templates here.
"""

from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-replace-me-in-production'

# SECURITY WARNING: don't run with debug turned on in production!
# Debug = True means detailed error pages. Turn to False for live sites.
DEBUG = True

# Allowed generic hosts for development.
ALLOWED_HOSTS = []

# Application definition
# Every time you create an 'app' (like 'blog' or 'api'), you must register it here!
INSTALLED_APPS = [
    # Django's built-in apps:
    'django.contrib.admin',       # The powerful Admin interface
    'django.contrib.auth',        # User authentication
    'django.contrib.contenttypes',# Core content types
    'django.contrib.sessions',    # User sessions
    'django.contrib.messages',    # Flash messages
    'django.contrib.staticfiles', # CSS, JS, Images

    # Our custom apps:
    'blog',
]

# Middleware intercepts requests/responses globally. 
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# The main router of the project
ROOT_URLCONF = 'demo_project.urls'

# Configuration for HTML Templates
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [], # Add global template folders here
        'APP_DIRS': True, # Looks inside app folders for 'templates'
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'demo_project.wsgi.application'


# Database
# By default, Django uses SQLite. For production (FastAPI/Spring Boot), you'd use PostgreSQL.
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',},
]


# Internationalization
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True


# Static files (CSS, JavaScript, Images)
STATIC_URL = 'static/'

# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
