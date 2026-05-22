from .base import *

DEBUG = False

ALLOWED_HOSTS = ['www.dartsbuddy.de', 'dartsbuddy.de']

CSRF_COOKIE_DOMAIN = 'dartsbuddy.de'
CSRF_TRUSTED_ORIGINS = ['https://dartsbuddy.de', 'https://www.dartsbuddy.de']

STATIC_ROOT = "/var/www/dartsbuddy.de/prod/static"