from .base import *

DEBUG = True

ALLOWED_HOSTS = ['127.0.0.1', 'dev.dartsbuddy.de']

CSRF_COOKIE_DOMAIN = 'dev.dartsbuddy.de'
CSRF_TRUSTED_ORIGINS = ['https://dev.dartsbuddy.de']

STATIC_ROOT = "/var/www/dartsbuddy.de/dev/static"