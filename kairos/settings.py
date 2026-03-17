""" Django settings for kairos project. """
import os
from pathlib import Path
from urllib.parse import urlparse

from django.contrib import messages  # type: ignore

from ae.base import load_dotenvs     # type: ignore


load_dotenvs()


mail_settings = os.environ.get("MCN_MAIL_URI", "")
if mail_settings:
    url_parts = urlparse(mail_settings)
    EMAIL_HOST = url_parts.hostname
    EMAIL_HOST_USER = url_parts.username
    EMAIL_HOST_PASSWORD = url_parts.password
    EMAIL_PORT = 587
    EMAIL_USE_TLS = True

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = os.path.dirname(os.path.dirname(__file__))

SECRET_KEY = os.environ.get('KAIROS_SECRET_KEY', 'django-insecure-secret-key-token')
DEBUG = THUMBNAIL_DEBUG = os.environ.get('DJANGO_DEBUG', '') != 'False'

ALLOWED_HOSTS = [
    'kairosgomera.eu.pythonanywhere.com',
    # 'kairos-gomera.org',
    # 'www.kairos-gomera.org',
    # 'kairos-gomera.eu',
    'pythonanywhere.com',
    '127.0.0.1',
    '127.0.1.1',
    '192.168.1.12',
    # 'aus',
    # 'kairos-gomera.wooo.com',
]

INSTALLED_APPS = [
    'djangocms_admin_style',    # django-cms admin style must be before django.contrib.admin

    # Django core
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.messages',
    'django.contrib.sessions',
    'django.contrib.sitemaps',
    'django.contrib.sites',
    'django.contrib.staticfiles',

    # django CMS
    'djangocms_versioning',     # must be before 'cms'
    'cms',
    'menus',

    # CMS dependencies
    'easy_thumbnails',
    'filer',
    'sekizai',
    'treebeard',

    # CMS plugins
    'djangocms_file',
    'djangocms_frontend',
    'djangocms_frontend.contrib.accordion',
    'djangocms_frontend.contrib.alert',
    'djangocms_frontend.contrib.badge',
    'djangocms_frontend.contrib.card',
    'djangocms_frontend.contrib.carousel',
    'djangocms_frontend.contrib.collapse',
    'djangocms_frontend.contrib.content',
    'djangocms_frontend.contrib.grid',
    'djangocms_frontend.contrib.image',
    'djangocms_frontend.contrib.jumbotron',
    'djangocms_frontend.contrib.link',
    'djangocms_frontend.contrib.listgroup',
    'djangocms_frontend.contrib.media',
    'djangocms_frontend.contrib.navigation',
    'djangocms_frontend.contrib.tabs',
    'djangocms_frontend.contrib.utilities',
    'djangocms_googlemap',
    'djangocms_icon',
    'djangocms_link',
    'djangocms_picture',
    'djangocms_style',
    'djangocms_text',
    'djangocms_video',

    # Forms
    'crispy_bootstrap4',
    'crispy_forms',

    # kairos apps
    'kairos',
    'mbr_announcements',
    'mbr_meeting_plugin',
    'mbr_messages',
    'mbr_news_plugin',
    'page_link_plugin',
]

MIDDLEWARE = [
    'cms.middleware.utils.ApphookReloadMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.locale.LocaleMiddleware',    # must be after Session/Auth, before Common
    'django.middleware.common.CommonMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'cms.middleware.user.CurrentUserMiddleware',
    'cms.middleware.page.CurrentPageMiddleware',
    'cms.middleware.toolbar.ToolbarMiddleware',
    'cms.middleware.language.LanguageCookieMiddleware',
    'kairos.middleware.MemberLanguages',
]

ROOT_URLCONF = 'kairos.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'kairos', 'templates')],
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.template.context_processors.i18n',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'sekizai.context_processors.sekizai',
                'cms.context_processors.cms_settings',
                'django.template.context_processors.media',
                'django.template.context_processors.csrf',
                'django.template.context_processors.tz',
                'django.template.context_processors.static',
            ],
            'loaders': [
                'django.template.loaders.filesystem.Loader',
                'django.template.loaders.app_directories.Loader',
            ],
        },
    },
]

# uncomment to enable intelligent recognition of focus points (subject_location from django-filer)
# THUMBNAIL_PROCESSORS = (
#     'easy_thumbnails.processors.colorspace',
#     'easy_thumbnails.processors.autocrop',
#     'filer.thumbnail_processors.scale_and_crop_with_subject_location',
#     'easy_thumbnails.processors.filters',
# )

WSGI_APPLICATION = 'kairos.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'project.db',
        'CONN_MAX_AGE': 0,              # recommended for Sqlite, but could be removed because default is 0 anyway
        'OPTIONS': {'timeout': 20},     # prevents "database is locked" in CMS operations
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

SITE_ID = 1

LANGUAGE_CODE = 'en'

CMS_LANGUAGES = {
    SITE_ID: [
        {'code': 'en', 'name': "English"},
        {'code': 'es', 'name': "Español"},
        {'code': 'de', 'name': "Deutsch"},
    ],
    'default': {'hide_untranslated': False},
}
LANGUAGES = tuple((lang['code'], lang['name']) for lang in CMS_LANGUAGES[SITE_ID])  # type: ignore

TIME_ZONE = 'Atlantic/Canary'
USE_I18N = True
USE_TZ = True

# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/3.1/howto/static-files/
STATIC_URL = '/static/'
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'kairos', 'static')]
STATIC_ROOT = os.path.join(DATA_DIR, 'static')

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(DATA_DIR, 'media')

DEFAULT_AUTO_FIELD = 'django.db.models.AutoField'

# django CMS
CMS_CONFIRM_VERSION4 = True     # actually only needed for migration from CMS 3 to 4, but still included in CMS 5
CMS_PERMISSION = True           # https://docs.django-cms.org/en/release-4.1.x/topics/permissions.html
CMS_TEMPLATES = (('base.html', 'Default'),)

# djangocms-frontend
DJANGOCMS_FRONTEND_FRAMEWORK = 'bootstrap5'
DJANGOCMS_VERSIONING_LOCK_VERSIONS = False  # set True to prevent concurrent editing

# crispy-forms (still using bootstrap4, as well as CDN-links, data-toggle/data-target/data-dismiss → data-bs-*)
CRISPY_ALLOWED_TEMPLATE_PACKS = ('bootstrap4',)
CRISPY_FAIL_SILENTLY = not DEBUG
CRISPY_TEMPLATE_PACK = 'bootstrap4'

# allow CMS toolbar iframes
X_FRAME_OPTIONS = 'SAMEORIGIN'

# Bootstrap alert classes for Django messages
MESSAGE_TAGS = {
    messages.DEBUG:     'alert-secondary',
    messages.INFO:      'alert-info',
    messages.SUCCESS:   'alert-success',
    messages.WARNING:   'alert-warning',
    messages.ERROR:     'alert-danger',
}

# field content validators
FIELD_VALIDATOR_RE_MSG = {
    'first_name': (
        r'^([^\W_]|[ -])+$',
        "'First name' can only consist of letters, numbers, spaces or hyphens."),
    'phone': (
        r'^[\+\d -]+$',
        "'Phone' consists of a plus sign, a 2-digit country code, and a space, followed by digits and spaces."),
}
