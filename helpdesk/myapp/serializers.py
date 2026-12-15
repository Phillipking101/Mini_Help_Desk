
from rest_framework import serializers
from .models import TaskDetail


class TaskDetailSerializer(serializers.ModelSerializer):

    class Meta:
        model = TaskDetail
        fields = '__all__'

        read_only_fields = ['id', 'TASK_CREATED_BY', 'TASK_CREATED_ON', 'TASK_STATUS', 'TASK_CLOSED_BY', 'TASK_CLOSED_ON']

class AdminTaskDetailSerializer(serializers.ModelSerializer):

    class Meta:
        model = TaskDetail
        fields = '__all__'

        read_only_fields = ['id', 'TASK_CREATED_BY', 'TASK_CREATED_ON']