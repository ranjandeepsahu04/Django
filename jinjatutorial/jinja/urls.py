# from django.contrib import admin
from django.urls import path
from .import views
# from .views import info, index

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('', index, name='index'),
    path('info/', info, name='info'),
]


