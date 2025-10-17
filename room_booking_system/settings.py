from pathlib import Path
import pymysql
from decouple import config

pymysql.install_as_MySQLdb()  # Enable PyMySQL as MySQL backend

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'django-insecure-$))$linnq%u372h2xc0_gpfp5k$aw(n(jyn!y1q4(#=+llqp&3'
DEBUG = True
# Allow access from local network and phones
ALLOWED_HOSTS = ['*']  # Allow all hosts for local development

# Installed apps
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'accounts.apps.AccountsConfig',  # Your accounts app
    'booking',  # Your booking app
    'django.contrib.sites',
    'allauth',
    'allauth.account',
    'allauth.socialaccount',
    'allauth.socialaccount.providers.google',
    
]

SITE_ID = 1

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'allauth.account.middleware.AccountMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'room_booking_system.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],  # Use templates/ directory
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'booking.context_processors.room_types',  # Add booking context
                'booking.context_processors.active_announcements',  # Add announcements globally
            ],
        },
    },
]

WSGI_APPLICATION = 'room_booking_system.wsgi.application'

# ✅ MySQL database configuration
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'room_booking',
        'USER': 'Rith',
        'PASSWORD': '123456',
        'HOST': 'localhost',
        'PORT': '3307',
        'OPTIONS': {
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
            'charset': 'utf8mb4',
        },
    }
}

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# Internationalization
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Phnom_Penh'  # Cambodia timezone
USE_I18N = True
USE_TZ = True

# Static and Media files
STATIC_URL = '/static/'
STATICFILES_DIRS = [
    BASE_DIR / 'static',
    BASE_DIR / 'templates' / 'SignIn-RegisterPage',
]
STATIC_ROOT = BASE_DIR / 'staticfiles'

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Default PK field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# ✅ Custom user model (FIXED - only one declaration)
AUTH_USER_MODEL = 'accounts.User'



# Auth redirect settings for Allauth
LOGIN_URL = '/accounts/login/'
LOGIN_REDIRECT_URL = '/accounts/setting/'
ACCOUNT_LOGOUT_REDIRECT_URL = '/accounts/login/'

# ✅ Email backend for development
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
DEFAULT_FROM_EMAIL = 'Room Booking System <noreply@rupp.edu.kh>'
EMAIL_SUBJECT_PREFIX = '[Room Booking] '
ADMIN_EMAIL = 'admin@rupp.edu.kh'

# For production email (commented out for now)
# EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
# EMAIL_HOST = 'smtp.gmail.com'
# EMAIL_PORT = 587
# EMAIL_USE_TLS = True
# EMAIL_HOST_USER = 'your-email@gmail.com'
# EMAIL_HOST_PASSWORD = 'your-app-password'


AUTHENTICATION_BACKENDS = [
    'django.contrib.auth.backends.ModelBackend',
    'allauth.account.auth_backends.AuthenticationBackend',
]

# Google provider settings for django-allauth
SOCIALACCOUNT_PROVIDERS = {
    'google': {
        'SCOPE': [
            'profile',
            'email',
            'https://www.googleapis.com/auth/calendar',  # Full calendar access
        ],
        'AUTH_PARAMS': {
            'access_type': 'offline',  # Changed to offline to get refresh tokens
            'prompt': 'consent',  # Force consent screen to get refresh token
        },
        'OAUTH_PKCE_ENABLED': True,
        # Allow any Google account (no domain restrictions)
        'VERIFIED_EMAIL': True,
        'VERSION': 'v2',  # Use Google OAuth v2
    }
}

# AllAuth settings (updated for latest version)
ACCOUNT_LOGIN_METHODS = {'email'}
ACCOUNT_SIGNUP_FIELDS = ['email*', 'password1*', 'password2*']
ACCOUNT_EMAIL_VERIFICATION = 'optional'  # Change to 'mandatory' for production
ACCOUNT_UNIQUE_EMAIL = True
ACCOUNT_LOGIN_ON_PASSWORD_RESET = True
ACCOUNT_LOGOUT_ON_PASSWORD_CHANGE = False
ACCOUNT_PRESERVE_USERNAME_CASING = False
ACCOUNT_SESSION_REMEMBER = True
ACCOUNT_RATE_LIMITS = {
    'login_failed': '5/5m',  # 5 attempts per 5 minutes
}

# Social account settings - Open for all Google accounts
SOCIALACCOUNT_AUTO_SIGNUP = True  # Automatically create accounts for new Google users
SOCIALACCOUNT_EMAIL_VERIFICATION = 'none'  # Skip email verification for Google accounts
SOCIALACCOUNT_QUERY_EMAIL = True  # Always ask for email permission
SOCIALACCOUNT_LOGIN_ON_GET = True  # Allow login via GET request
SOCIALACCOUNT_STORE_TOKENS = True  # Store access tokens for Google Calendar integration
SOCIALACCOUNT_ADAPTER = 'accounts.adapters.CustomSocialAccountAdapter'

# Allow any email domain for Google OAuth (no restrictions)
SOCIALACCOUNT_EMAIL_REQUIRED = True
SOCIALACCOUNT_EMAIL_AUTHENTICATION = True
SOCIALACCOUNT_EMAIL_AUTHENTICATION_AUTO_CONNECT = True  # Auto-connect to existing accounts with same email

# Additional settings to help with redirect URI
ACCOUNT_DEFAULT_HTTP_PROTOCOL = 'http'  # Use http for local development

# Custom adapter for handling Google signup
SOCIALACCOUNT_ADAPTER = 'accounts.adapters.CustomSocialAccountAdapter'

# ✅ PUBLIC ACCESS SETTINGS - Allow anyone to sign in with Google
# These settings ensure your app works for ALL Google users once OAuth is published
SOCIALACCOUNT_EMAIL_AUTHENTICATION_AUTO_CONNECT = True  # Auto-connect accounts with same email
ACCOUNT_EMAIL_VERIFICATION = 'none'  # No email verification required for public access
SOCIALACCOUNT_EMAIL_VERIFICATION = 'none'  # No email verification for Google users

# ✅ Production-ready settings for Google OAuth
# When you deploy, these settings allow unlimited public access
SOCIALACCOUNT_LOGIN_ON_GET = True  # Allow login via GET requests
ACCOUNT_LOGOUT_ON_GET = True  # Allow logout via GET requests