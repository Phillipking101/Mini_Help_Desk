
from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from .models import TaskDetail


class HelpDeskAPITests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='testpassword123'
        )

        self.admin = User.objects.create_user(
            username='adminuser',
            password='adminpassword123',
            is_staff=True
        )

        self.another_user = User.objects.create_user(
            username='anotheruser',
            password='anotherpassword123'
        )

        self.task = TaskDetail.objects.create(
            TASK_TITLE='Test Task',
            TASK_CREATED_BY=self.user,
            TASK_DUE_DATE='2026-12-20T10:00:00Z',
            TASK_DESCRIPTION='Testing the help desk API'
        )

        self.another_task = TaskDetail.objects.create(
            TASK_TITLE='Another User Task',
            TASK_CREATED_BY=self.another_user,
            TASK_DUE_DATE='2026-12-23T10:00:00Z',
            TASK_DESCRIPTION='This belongs to another user'
        )

    # Test 1: Unauthenticated users cannot view tickets
    def test_unauthenticated_user_cannot_view_tasks(self):
        response = self.client.get('/api/tasks/')

        self.assertEqual(
            response.status_code,
            status.HTTP_401_UNAUTHORIZED
        )

    # Test 2: A normal user can create a ticket
    def test_user_can_create_task(self):
        self.client.force_authenticate(user=self.user)

        data = {
            'TASK_TITLE': 'New Task',
            'TASK_DUE_DATE': '2026-12-22T10:00:00Z',
            'TASK_DESCRIPTION': 'A newly created task'
        }

        response = self.client.post('/api/tasks/', data)

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(
            TaskDetail.objects.count(),
            3
        )

    # Test 3: A user cannot view another user's ticket
    def test_user_cannot_view_another_users_task(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get(
            f'/api/tasks/{self.another_task.id}/'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND
        )

    # Test 4: A user cannot update another user's ticket
    def test_user_cannot_update_another_users_task(self):
        self.client.force_authenticate(user=self.user)

        data = {
            'TASK_TITLE': 'Changed Title',
            'TASK_DUE_DATE': '2026-12-24T10:00:00Z',
            'TASK_DESCRIPTION': 'Trying to change another ticket'
        }

        response = self.client.put(
            f'/api/tasks/{self.another_task.id}/',
            data
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND
        )

    # Test 5: A user cannot delete another user's ticket
    def test_user_cannot_delete_another_users_task(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.delete(
            f'/api/tasks/{self.another_task.id}/'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_404_NOT_FOUND
        )

        self.assertTrue(
            TaskDetail.objects.filter(
                id=self.another_task.id
            ).exists()
        )

    # Test 6: A normal user can partially update their own ticket
    def test_user_can_patch_own_task(self):
        self.client.force_authenticate(user=self.user)

        data = {
            'TASK_TITLE': 'Updated Test Task'
        }

        response = self.client.patch(
            f'/api/tasks/{self.task.id}/',
            data
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.task.refresh_from_db()

        self.assertEqual(
            self.task.TASK_TITLE,
            'Updated Test Task'
        )

    # Test 7: An administrator can change ticket status
    def test_admin_can_change_task_status(self):
        self.client.force_authenticate(user=self.admin)

        data = {
            'TASK_STATUS': 'Resolved'
        }

        response = self.client.patch(
            f'/api/tasks/{self.task.id}/',
            data
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.task.refresh_from_db()

        self.assertEqual(
            self.task.TASK_STATUS,
            'Resolved'
        )

    # Test 8: A normal user cannot change ticket status
    def test_user_cannot_change_task_status(self):
        self.client.force_authenticate(user=self.user)

        data = {
            'TASK_STATUS': 'Resolved'
        }

        response = self.client.patch(
            f'/api/tasks/{self.task.id}/',
            data
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.task.refresh_from_db()

        self.assertEqual(
            self.task.TASK_STATUS,
            'Open'
        )

    # Test 9: A normal user can only see their own tickets
    def test_user_can_only_view_own_tasks(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.get('/api/tasks/')

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(len(response.data), 1)

    # Test 10: An administrator can see all tickets
    def test_admin_can_view_all_tasks(self):
        self.client.force_authenticate(user=self.admin)

        response = self.client.get('/api/tasks/')

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(len(response.data), 2)
