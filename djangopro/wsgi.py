"""
WSGI config for djangopro project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/wsgi/
"""

import sys
import os

# Path to your project
path = '/home/srideviasara/djangopro'
if path not in sys.path:
    sys.path.append(path)

# Set Django settings
os.environ['DJANGO_SETTINGS_MODULE'] = 'djangopro.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()