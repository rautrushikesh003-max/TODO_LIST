from django.shortcuts import render,redirect,get_object_or_404
from django.urls import reverse
from .models import Task
# Create your views here.

def task_list(req):
    task=Task.objects.all().order_by('-create_at')
    return render(req,'task_list.html',{'tasks':task})

def task_create(req):
    if req.method=='POST':
        title = req.POST.get('title', '').strip()
        desc = req.POST.get('desc', '')
        if title:
            Task.objects.create(title=title, desc=desc)
            return redirect('todo:task_list')
        else:
            error = "title cannot be empty"
            return render(req,'task_form.html', {'error': error})
    return render(req,'task_form.html')
def task_update(req,pk):
    task = get_object_or_404(Task,pk=pk)
    if req.method == 'POST':
         title = req.POST.get('title', '').strip()
         desc = req.POST.get('desc', '') 
         completed = req.POST.get('completed') == 'on'

         if title:
            task.title=title
            task.desc =desc
            task.completed=completed
            task.save()
            return redirect('todo:task_list')
         else:
            return render(req,'task_form.html',{'task':task,'error':"title cannot be empty"})
    return render(req,'task_form.html',{'task':task})
def task_delete(req,pk):
    task = get_object_or_404(Task,pk=pk)
    if req.method == "POST":
        task.delete()
        return redirect('todo:task_list')
    return render(req,'task_confirm_delete.html',{'task':task})
