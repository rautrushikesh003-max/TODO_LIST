from .models import Task
from django.contrib import admin

# Register your models here.
@admin.register(Task)
class Taskadmin(admin.ModelAdmin):
    list_display=('title','completed','create_at')
    list_filter=('completed','create_at')
    search_fields = ('title','desc')
    ordering = ('-create_at',)

