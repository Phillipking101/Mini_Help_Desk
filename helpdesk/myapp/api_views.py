
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .models import TaskDetail
from .serializers import TaskDetailSerializer, AdminTaskDetailSerializer


class TaskListCreateAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def choose_serializer(self):
        if self.request.user.is_staff:
            return AdminTaskDetailSerializer

        return TaskDetailSerializer

    def get(self, request):
        if request.user.is_staff:
            tasks = TaskDetail.objects.all()
        else:
            tasks = TaskDetail.objects.filter(
                TASK_CREATED_BY=request.user
            )

        selected_serializer = self.choose_serializer()
        serializer = selected_serializer(tasks, many=True)

        return Response(serializer.data)

    def post(self, request):
        selected_serializer = self.choose_serializer()
        serializer = selected_serializer(data=request.data)

        if serializer.is_valid():
            serializer.save(TASK_CREATED_BY=request.user)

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
                TASK_CREATED_BY=user
            )

        except TaskDetail.DoesNotExist:
            return None

    def choose_serializer(self, user):
        if user.is_staff:
            return AdminTaskDetailSerializer

        return TaskDetailSerializer

    def get(self, request, pk):
        task = self.get_object(pk, request.user)

        if task is None:
            return Response(
                {"error": "Task not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        selected_serializer = self.choose_serializer(request.user)
        serializer = selected_serializer(task)

        return Response(serializer.data)

    def put(self, request, pk):
        task = self.get_object(pk, request.user)

        if task is None:
            return Response(
                {"error": "Task not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        selected_serializer = self.choose_serializer(request.user)
        serializer = selected_serializer(task, data=request.data)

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

    def patch(self, request, pk):
        task = self.get_object(pk, request.user)

        if task is None:
            return Response(
                {"error": "Task not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        selected_serializer = self.choose_serializer(request.user)

        serializer = selected_serializer(
            task,
            data=request.data,
            partial=True
        )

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
