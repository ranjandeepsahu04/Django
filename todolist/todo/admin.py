

# Register your models here.
from django.contrib import admin
from .models import List, Task

admin.site.register(List)
admin.site.register(Task)
