from django.shortcuts import render, redirect
from .models import Task

def view_all_tasks(request):
    task = Task.objects.all()
    
    return render(request, 'todo.html', {"task": task})

def delete_task(request, id):
    task = Task.objects.get(id=id)
    task.delete()
    return redirect('/')

def edit_task(request, id):
    task = Task.objects.get(id=id)
    is_completed = True if request.POST.get("is_completed") else False
    
    if request.POST:
        task.title = request.POST.get('title')
        task.description = request.POST.get('desc')
        task.deadline = request.POST.get('deadline')
        task.is_completed = is_completed
        task.save()
        return redirect("/")
    
    return render(request, 'edit.html', {"task": task})

def addtask(request):
    if request.POST:
        title = request.POST.get('title')
        description = request.POST.get('desc')
        deadline = request.POST.get('deadline')
        is_completed = True if request.POST.get("is_completed") else False
                
        Task.objects.create(
            title = title,
            description = description,
            deadline = deadline,
            is_completed = is_completed
        )
        
        return redirect("/")

