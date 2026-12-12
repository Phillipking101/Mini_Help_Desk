
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .models import TaskDetail
from .serializers import TaskDetailSerializer


class TaskListCreateAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):
        if request.user.is_staff:
            tasks = TaskDetail.objects.all()
        else:
            tasks = TaskDetail.objects.filter(
                TASK_CREATED_BY=str(request.user)
            )

        serializer = TaskDetailSerializer(tasks, many=True)

        return Response(serializer.data)

    def post(self, request):
        serializer = TaskDetailSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(TASK_CREATED_BY=str(request.user))

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

class TaskDetailAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get_object(self, pk, user):
        try:
            if user.is_staff:
                return TaskDetail.objects.get(pk=pk)

            return TaskDetail.objects.get(
                pk=pk,
                TASK_CREATED_BY=str(user)
            )

        except TaskDetail.DoesNotExist:
            return None

    def get(self, request, pk):
        task = self.get_object(pk, request.user)

        if task is None:
            return Response(
                {"error": "Task not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = TaskDetailSerializer(task)
        return Response(serializer.data)

    def put(self, request, pk):
        task = self.get_object(pk, request.user)

        if task is None:
            return Response(
                {"error": "Task not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = TaskDetailSerializer(task, data=request.data)

        if serializer.is_valid():
            serializer.save(
                TASK_CREATED_BY=task.TASK_CREATED_BY,
                TASK_CREATED_ON=task.TASK_CREATED_ON
            )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    def delete(self, request, pk):
        task = self.get_object(pk, request.user)

        if task is None:
            return Response(
                {"error": "Task not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        task.delete()

        return Response(
            {"message": "Task deleted successfully"},
            status=status.HTTP_200_OK
        )