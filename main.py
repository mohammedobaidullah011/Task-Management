import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "task_api.settings")

from django.core.asgi import get_asgi_application

django_app = get_asgi_application()


async def app(scope, receive, send):
    await django_app(scope, receive, send)
