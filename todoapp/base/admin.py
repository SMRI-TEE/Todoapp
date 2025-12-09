from django.contrib import admin
from .models import TodoType,Todo
# Register your models here.
admin.site.register(TodoType)
admin.site.register(Todo)