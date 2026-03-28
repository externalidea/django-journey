from django.shortcuts import render,redirect
from .models import Task

def task_list(request):
    tasks = Task.objects.all()
    return render(request,'task_list.html', {'tasks': tasks})

def task_add(request):
    if request.method == 'POST':
        title = request.POST['title']   
        text = request.POST['text']
        start_date = request.POST['start_date']
        end_date = request.POST['end_date']
        Task.objects.create(
            title=title, text=text, start_date=start_date, end_date=end_date
        )
        return redirect('task_list')
    return render(request, 'task_add.html')

def task_delete(request, id):
    task = Task.objects.get(id=id)
    task.delete()
    return redirect('task_list')

