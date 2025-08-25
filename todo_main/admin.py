from django.contrib import admin
from .models import Task

# Register your models here.
class TaskAdmin(admin.ModelAdmin):
	list_filter = ('task', 'updated_at', 'is_completed')
	search_fields = ('task',)
	list_display = ('task', 'is_completed')

admin.site.register(Task, TaskAdmin)
