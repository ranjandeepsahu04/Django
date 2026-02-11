from django.shortcuts import render, get_object_or_404, redirect
from .models import List, Task


# LIST VIEW
def list_list(request):
    lists = List.objects.all()
    return render(request, "list_list.html", {"lists": lists})


# DETAIL VIEW
def list_detail(request, pk):
    todo_list = get_object_or_404(List, pk=pk)
    tasks = todo_list.tasks.all()
    return render(request, "list_detail.html", {
        "todo_list": todo_list,
        "tasks": tasks
    })


# CREATE LIST
def list_create(request):
    if request.method == "POST":
        name = request.POST.get("name")
        List.objects.create(name=name)
        return redirect("list-list")

    return render(request, "list_form.html")


# DELETE LIST
def list_delete(request, pk):
    todo_list = get_object_or_404(List, pk=pk)
    if request.method == "POST":
        todo_list.delete()
        return redirect("list-list")

    return render(request, "confirm_delete.html", {"object": todo_list})


# CREATE TASK
def task_create(request, pk):
    todo_list = get_object_or_404(List, pk=pk)

    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")
        Task.objects.create(
            todo_list=todo_list,
            title=title,
            description=description
        )
        return redirect("list-detail", pk=pk)

    return render(request, "task_form.html", {"todo_list": todo_list})
