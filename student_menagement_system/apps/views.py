from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from . models import studentsModel, teacherModels,Mark,VideoModel,ClassModel
from . forms import teacherForm
from . forms import studentForm
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from .forms import StudentRegisterForm, TeacherRegisterForm,VideoForm
from .models import VideoModel
# Home page
def base(request):
    sm = studentsModel.objects.all()
    tr = teacherModels.objects.all()
    return render(request, 'index.html', {'sm': sm, 'tr': tr})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            messages.error(request, "Invalid username or password")
    return render(request, 'login.html')






def student_register(request):
    if request.method == 'POST':
        form = StudentRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Student account created successfully.")
            return redirect('login')
    else:
        form = StudentRegisterForm()
    return render(request, 'register.html', {'form': form, 'title': 'Register Student'})

def teacher_register(request):
    if request.method == 'POST':
        form = TeacherRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Teacher account created successfully.")
            return redirect('login')
    else:
        form = TeacherRegisterForm()
    return render(request, 'register.html', {'form': form, 'title': 'Register Teacher'})



def logout_view(request):
    logout(request)
    return redirect('login')

def teacher_all(request):
    tr = teacherModels.objects.all()
    return render(request, 'teacherall.html',{'tr':tr})

def teacher(request, pk):
    tr = teacherModels.objects.get(pk=pk)
    return render(request, 'teacher.html', {'tr': tr})

def crateteacher(request):
    form = teacherForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('index')
    return render(request, 'teacherCreate.html', {'form': form})

def update_teacher(request,pk):
    teacher=teacherModels.objects.get(pk=pk)
    form=teacherForm(request.POST or None,instance=teacher)
    if form.is_valid():
        form.save()
        return redirect('index')
    return render(request,"updateteacher.html",{'form':form})

def delete_teacher(request, pk):
    tr = get_object_or_404(teacherModels, pk=pk)
    tr.delete()
    return redirect('index')

def student_all(request):
    sm = studentsModel.objects.all()
    return render(request,'studentall.html',{'sm': sm})

def student(request,pk):
    sm = studentsModel.objects.get(pk=pk)
    return render(request,'student.html',{'sm': sm})

def student_create(request):
    form=studentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('index')
    return render(request,'student_create.html',{'form':form})

def student_update(request,pk):
    sm=studentsModel.objects.get(pk=pk)
    form=studentForm(request.POST or None,instance=sm)
    if form.is_valid():
        form.save()
        return redirect('index')
    return render(request,'student_update.html',{'form':form})

def student_delete(request,pk):
    delt=studentsModel.objects.get(pk=pk)
    delt.delete()
    return redirect('index')


# views.py
def mark_list(request, pk):
    student = studentsModel.objects.get(pk=pk)
    marks = Mark.objects.filter(student=student)
    return render(request, 'mark.html', {'student': student, 'marks': marks})


# class
def classes(request):
    vm = VideoModel.objects.all()
    return render(request,'class.html',{'vm': vm})

def classslt(request):
    vm = VideoModel.objects.all()
    return render(request,'classvideo.html',{'vm': vm})

# views.py
from django.shortcuts import render, get_object_or_404


def class_videos(request, slug):
    class_instance = get_object_or_404(ClassModel, slug=slug)
    videos = VideoModel.objects.filter(classes=class_instance)
    return render(request, 'class_videos.html', {
        'videos': videos,
        'class': class_instance
    })

def classupdate(request, pk):
    vm = VideoModel.objects.get(pk=pk)
    form = VideoForm(request.POST or None, request.FILES or None, instance=vm)
    if form.is_valid():
        form.save()
        return redirect('class')  # 'class' is your path name in urls.py
    return render(request, 'classupdate.html', {'form': form})

