# Placeholder for Django settings
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

ALLOWED_HOSTS = ["localhost", "127.0.0.1"]

ROOT_URLCONF = "project.urls"

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'project.middleware.TenantMiddleware',
    'django.middleware.common.CommonMiddleware',
]

# Basic placeholder settings
INSTALLED_APPS = [
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.auth',
    'app'
]

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',  # 👈 this is the missing/invalid key
        'NAME': 'postgres',                # 👈 the DB you created in psql
        'USER': 'postgres',                         # or the user you created, like 'rajesh'
        'PASSWORD': 'password',                # make sure it's correct
        'HOST': 'localhost',
        'PORT': '5432',
    }
}