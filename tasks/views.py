from django.shortcuts import render
from .models import Task


def index(request):
    return render(request, "tasks/index.html")


def task_list(request):
    tasks = Task.objects.all()

    return render(request, "tasks/task_list.html", {
        "tasks": tasks
    })
