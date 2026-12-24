import os
from pathlib import Path
from urllib.parse import urlparse,unquote
BASE_DIR=Path(__file__).resolve().parent.parent
env_file=BASE_DIR/'.env'
if env_file.exists():
 for raw in env_file.read_text(encoding='utf-8').splitlines():
  line=raw.strip()
  if line and not line.startswith('#') and '=' in line:
   key,value=line.split('=',1);os.environ.setdefault(key.strip(),value.strip().strip('"').strip("'"))
SECRET_KEY=os.getenv('SECRET_KEY','local-dev-key-change-before-deploy')
DEBUG=os.getenv('DEBUG','True').lower()=='true'
ALLOWED_HOSTS=[x.strip() for x in os.getenv('ALLOWED_HOSTS','localhost,127.0.0.1').split(',') if x.strip()]
if os.getenv('RENDER_EXTERNAL_HOSTNAME'): ALLOWED_HOSTS.append(os.environ['RENDER_EXTERNAL_HOSTNAME'])
INSTALLED_APPS=['django.contrib.admin','django.contrib.auth','django.contrib.contenttypes','django.contrib.sessions','django.contrib.messages','django.contrib.staticfiles','rest_framework','corsheaders','guidance']
MIDDLEWARE=['django.middleware.security.SecurityMiddleware']+(['whitenoise.middleware.WhiteNoiseMiddleware'] if __import__('importlib').util.find_spec('whitenoise') else [])+['corsheaders.middleware.CorsMiddleware','django.contrib.sessions.middleware.SessionMiddleware','django.middleware.common.CommonMiddleware','django.middleware.csrf.CsrfViewMiddleware','django.contrib.auth.middleware.AuthenticationMiddleware','django.contrib.messages.middleware.MessageMiddleware','django.middleware.clickjacking.XFrameOptionsMiddleware']
ROOT_URLCONF='config.urls'; TEMPLATES=[{'BACKEND':'django.template.backends.django.DjangoTemplates','DIRS':[],'APP_DIRS':True,'OPTIONS':{'context_processors':['django.template.context_processors.request','django.contrib.auth.context_processors.auth','django.contrib.messages.context_processors.messages']}}]; WSGI_APPLICATION='config.wsgi.application'
db_url=os.getenv('DATABASE_URL','')
if db_url.startswith(('postgres://','postgresql://')):
 u=urlparse(db_url);DATABASES={'default':{'ENGINE':'django.db.backends.postgresql','NAME':unquote(u.path.lstrip('/')),'USER':unquote(u.username or ''),'PASSWORD':unquote(u.password or ''),'HOST':u.hostname,'PORT':u.port or 5432,'CONN_MAX_AGE':600,'OPTIONS':{'sslmode':'require'} if not DEBUG else {}}}
else:DATABASES={'default':{'ENGINE':'django.db.backends.sqlite3','NAME':BASE_DIR/'db.sqlite3'}}
AUTH_PASSWORD_VALIDATORS=[{'NAME':'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},{'NAME':'django.contrib.auth.password_validation.MinimumLengthValidator'},{'NAME':'django.contrib.auth.password_validation.CommonPasswordValidator'}]
LANGUAGE_CODE='en-us';TIME_ZONE='UTC';USE_I18N=True;USE_TZ=True;STATIC_URL='static/';STATIC_ROOT=BASE_DIR/'staticfiles';STATICFILES_STORAGE='whitenoise.storage.CompressedManifestStaticFilesStorage' if __import__('importlib').util.find_spec('whitenoise') else 'django.contrib.staticfiles.storage.StaticFilesStorage';DEFAULT_AUTO_FIELD='django.db.models.BigAutoField'
REST_FRAMEWORK={'DEFAULT_PERMISSION_CLASSES':['rest_framework.permissions.IsAuthenticatedOrReadOnly'],'DEFAULT_AUTHENTICATION_CLASSES':['config.authentication.CsrfSessionAuthentication'],'DEFAULT_THROTTLE_CLASSES':['rest_framework.throttling.AnonRateThrottle'],'DEFAULT_THROTTLE_RATES':{'anon':'120/hour'}}
CORS_ALLOWED_ORIGINS=[x.strip() for x in os.getenv('CORS_ALLOWED_ORIGINS','http://localhost:5173').split(',') if x.strip()]; CORS_ALLOW_CREDENTIALS=True; CSRF_TRUSTED_ORIGINS=[x.strip() for x in os.getenv('CSRF_TRUSTED_ORIGINS','http://localhost:5173').split(',') if x.strip()]
SESSION_COOKIE_HTTPONLY=True; CSRF_COOKIE_SAMESITE='Lax';SESSION_COOKIE_SAMESITE='Lax'; SESSION_COOKIE_SECURE=not DEBUG;CSRF_COOKIE_SECURE=not DEBUG;SECURE_PROXY_SSL_HEADER=('HTTP_X_FORWARDED_PROTO','https')
EMAIL_BACKEND='guidance.email.ResendBackend' if os.getenv('RESEND_API_KEY') else ('django.core.mail.backends.console.EmailBackend' if DEBUG else 'django.core.mail.backends.dummy.EmailBackend');DEFAULT_FROM_EMAIL=os.getenv('DEFAULT_FROM_EMAIL','Career Compass <onboarding@resend.dev>');RESEND_API_KEY=os.getenv('RESEND_API_KEY','')
FRONTEND_URL=os.getenv('FRONTEND_URL','http://localhost:5173')
