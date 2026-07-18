from django.test import TestCase
from django.urls import reverse

from .models import Task


class TaskModelTests(TestCase):
    def test_str(self):
        task = Task.objects.create(title="Write docs")
        self.assertEqual(str(task), "Write docs")

    def test_default_status(self):
        task = Task.objects.create(title="Ship feature")
        self.assertEqual(task.status, Task.Status.TODO)


class ViewTests(TestCase):
    def test_home_page(self):
        Task.objects.create(title="Visible task")
        response = self.client.get(reverse("core:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Visible task")

    def test_health(self):
        response = self.client.get(reverse("core:health"))
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(
            response.content, {"status": "ok", "service": "nc-django-sample"}
        )
