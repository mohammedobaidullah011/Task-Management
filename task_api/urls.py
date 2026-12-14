from django.urls import path

from tasks import views


urlpatterns = [
    path("", views.home, name="home"),
    path("tasks/create/", views.create_task, name="create_task"),
    path("tasks/<int:task_id>/", views.view_task, name="view_task"),
    path("tasks/", views.view_all_tasks, name="view_all_tasks"),
]
