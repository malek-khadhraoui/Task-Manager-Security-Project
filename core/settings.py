# task_manager/settings.py
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = 'django-insecure-your-secret-key-here-change-in-production'
DEBUG = True
ALLOWED_HOSTS = ['127.0.0.1', 'localhost']

# Apps
INSTALLED_APPS = [
    'jazzmin',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'accounts',
    'tasks',
    'logss',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',  # CSRF protection
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'core.urls'
# settings.py
LANGUAGE_CODE = 'fr-fr'  # or 'en-us'

TIME_ZONE = 'Africa/Tunis'  # ← must be set

USE_I18N = True
USE_TZ = True  # ← if True, make sure your DB has timezone-aware datetimes
# Templates
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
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

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Password validation with strong hashing
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator', 'OPTIONS': {'min_length': 8}},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]
PASSWORD_HASHERS = [
    'django.contrib.auth.hashers.PBKDF2PasswordHasher',  # Secure hashing
]

# Session Configuration
SESSION_COOKIE_AGE = 1800  # 30 minutes
SESSION_EXPIRE_AT_BROWSER_CLOSE = True
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SECURE = False  # Set to True in production with HTTPS
CSRF_COOKIE_HTTPONLY = True
CSRF_COOKIE_SECURE = False

# Security Headers
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'

# Logging Configuration
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'security_file': {
            'level': 'INFO',
            'class': 'logging.FileHandler',
            'filename': BASE_DIR / 'logs' / 'security.log',
            'formatter': 'verbose',
        },
        'console': {
            'level': 'DEBUG',
            'class': 'logging.StreamHandler',
        },
    },
    'loggers': {
        'security': {
            'handlers': ['security_file', 'console'],
            'level': 'INFO',
            'propagate': False,
        },
    },
}

# Create logs directory
os.makedirs(BASE_DIR / 'logs', exist_ok=True)

STATIC_URL = 'static/'
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'dashboard'
LOGOUT_REDIRECT_URL = 'login'

AUTH_USER_MODEL = 'accounts.CustomUser'

JAZZMIN_SETTINGS = {
    # Basic branding
    "site_title": "TaskManager Admin",
    "site_header": "TaskManager",
    "site_brand": "TaskManager",
    "welcome_sign": "Bienvenue sur TaskManager - Application Sécurisée",
    "copyright": "ISLAIB - Projet Sécurité Web 2025/2026",
    
    # Search - ONLY your apps
    "search_model": ["accounts.CustomUser", "tasks.Task", "logss.SecurityLog"],
    
    # Top menu links
    "topmenu_links": [
        {"name": "Voir le site", "url": "/", "new_window": True},
        {"name": "Dashboard", "url": "/tasks/dashboard/", "new_window": True},
    ],
    
    # Sidebar settings
    "show_sidebar": True,
    "navigation_expanded": True,
    
    # Icons for YOUR models only
    "icons": {
        "accounts": "fas fa-users",
        "accounts.CustomUser": "fas fa-user-circle",
        "tasks": "fas fa-tasks",
        "tasks.Task": "fas fa-clipboard-list",
        "logss": "fas fa-shield-alt",
        "logss.SecurityLog": "fas fa-history",
        "auth.Group": "fas fa-users",
    },
    
    # UI Colors
    "primary_color": "#667eea",
    "secondary_color": "#764ba2",
    
    # Disable UI builder to prevent conflicts
    "show_ui_builder": False,
    
    # Related modals
    "related_modal_active": True,
    
    # Change form format
    "changeform_format": "horizontal_tabs",
    
    # Custom CSS (remove any old references)
    "custom_css": None,
    "custom_js": None,
    
    # Language
    "language_chooser": False,
}