from django.urls import path
from . import views

urlpatterns = [
    path("", views.list_list, name="list-list"),
    path("list/<int:pk>/", views.list_detail, name="list-detail"),
    path("list/create/", views.list_create, name="list-create"),
    path("list/<int:pk>/delete/", views.list_delete, name="list-delete"),
    path("list/<int:pk>/task/create/", views.task_create, name="task-create"),
]
