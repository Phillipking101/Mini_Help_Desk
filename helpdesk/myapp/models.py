
from django.db import models
from django.contrib.auth.models import User

# Task Details Model
class TaskDetail(models.Model):
    TASK_TITLE = models.CharField(max_length=100)
    TASK_CREATED_BY = models.ForeignKey(User, on_delete=models.CASCADE)
    TASK_CLOSED_BY = models.CharField(max_length=100, null=True)
    TASK_CREATED_ON = models.DateTimeField(auto_now_add=True, null=True)
    TASK_CLOSED_ON = models.DateTimeField(null=True)
    TASK_DUE_DATE = models.DateTimeField()
    TASK_DESCRIPTION = models.CharField(max_length=200)
    TASK_HOLDER = models.CharField(max_length=100, null=True)

    choice = [
        ('Open', 'Open'),
        ('In Progress', 'In Progress'),
        ('Resolved', 'Resolved'),
    ]

    TASK_STATUS = models.CharField(max_length=100, choices=choice, default='Open')
