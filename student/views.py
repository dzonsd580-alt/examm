from django.shortcuts import render,redirect,get_object_or_404
from .models import Student


def student_list(request):
    stu=Student.objects.all()
    return render(request, 'list.html',{'stu':stu})

def add_student(request):
    if request.method == "POST":
        Student.objects.create(
            first_name=request.POST.get('first_name'),
            last_name=request.POST.get('last_name'),
            phone=request.POST.get('phone'),
            age=request.POST.get('age'),
        )
        return redirect('home')
    return render(request, 'add.html' )

def update_info(request, pk):
    studs=get_object_or_404(Student,pk=pk)
    if request.method == "POST":
        studs.first_name=request.POST.get('first_name')
        studs.last_name=request.POST.get('last_name')
        studs.phone=request.POST.get('phone')
        studs.save()
        return redirect('home')
    return render(request , 'update.html', {'stu':studs})


def delete_info(request,pk):
    stu=get_object_or_404(Student, pk=pk)
    if request.method=="POST":
        stu.delete()
        return redirect('home')
    return render(request, 'delete.html', {'stu':stu})


