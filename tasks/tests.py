from django.test import TestCase
from .models import Task

class TaskModelTest(TestCase):
    def test_task_creation(self):
        task = Task.objects.create(title="Learn Django")
        self.assertEqual(str(task), "Learn Django")
        self.assertFalse(task.completed)
