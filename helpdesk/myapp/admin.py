from django.contrib import admin
from .models import TaskDetail

# Register your models here.

#Task Details Admin
class TaskDetailsAdmin(admin.ModelAdmin):
    list_display = ('id', 'TASK_TITLE', 'TASK_CREATED_BY', 'TASK_CLOSED_BY', 'TASK_CREATED_ON', 'TASK_CLOSED_ON', 'TASK_DUE_DATE', 'TASK_DESCRIPTION', 'TASK_HOLDER', 'TASK_STATUS')
admin.site.register(TaskDetail, TaskDetailsAdmin)