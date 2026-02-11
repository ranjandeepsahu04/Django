from django.urls import path
from . import views

urlpatterns = [
    path('', views.django_template_view, name='home'),
    path('jinja/', views.jinja_template_view, name='jinja'),
]
