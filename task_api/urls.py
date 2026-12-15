from django.urls import path

from tasks import views


urlpatterns = [
    path("", views.home),
    path("api/docs/", views.swagger_ui),
    path("api/schema/", views.api_schema),
    path("api/tasks/", views.task_list),
    path("api/tasks/<int:task_id>/", views.task_detail),
]
