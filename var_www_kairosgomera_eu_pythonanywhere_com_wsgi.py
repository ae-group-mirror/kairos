import os
import sys
from dotenv import load_dotenv

path = '/home/kairosgomera/kairos'
if path not in sys.path:
    sys.path.append(path)

load_dotenv()

os.environ['DJANGO_SETTINGS_MODULE'] = 'kairos.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
