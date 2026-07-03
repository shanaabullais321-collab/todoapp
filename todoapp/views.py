from django.shortcuts import render,redirect
from . models import Task
# Create your views here.
def home(request):
    item=Task.objects.all()
    if request.method=='POST':
        a=request.POST.get('Task-Name')
        b=request.POST.get('Task-date')
        Task.objects.create(taskname=a,date=b)
    return render(request,'index.html',{'item':item})
def delete_task(request,id):
    items=Task.objects.filter(id=id)
    items.delete()
    return redirect('home')
def update_task(request,id):
    a=Task.objects.get(id=id)
    if request.method=='POST':
        a.taskname=request.POST.get('taskname')
        a.date=request.POST.get('taskdate')
        a.save()
        return redirect('home')
    return render(request,'update.html',{'a':a})