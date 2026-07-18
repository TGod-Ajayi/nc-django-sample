from django.shortcuts import render
from django.http import JsonResponse

from .models import Task


def home(request):
    """Render the homepage with the list of tasks."""
    tasks = Task.objects.all()
    return render(request, "core/home.html", {"tasks": tasks})


def health(request):
    """Simple JSON health-check endpoint."""
    return JsonResponse({"status": "ok", "service": "nc-django-sample"})
