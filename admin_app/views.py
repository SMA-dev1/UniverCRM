from django.shortcuts import render, redirect
from .models import *
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .forms import FacultyForm, KofedraForm, SubjectForm, TeacherForm, GroupForm, StudentForm
from . import services

def login_required_decorator(func):
    return login_required(func, login_url='login_page')

@login_required_decorator
def logout_page(request):
    return redirect('login_page')

def login_page(request):
    if request.POST:
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home_page')

    return render(request, 'login.html')

@login_required_decorator
def home_page(request):
    faculties = services.get_faculty()
    kofedras = services.get_kofedra()
    subjects = services.get_subject()
    teachers = services.get_teacher()
    groups = services.get_group()
    students = services.get_student()
    ctx = {
        'counts': {
            'faculties': len(faculties),
            'kofedras': len(kofedras),
            'subjects': len(subjects),
            'teachers': len(teachers),
            'groups': len(groups),
            'students': len(students)
        }
    }
    return render(request, 'index.html', ctx)

@login_required_decorator
def faculty_create(request):
    form = FacultyForm(request.POST or None)
    if request.POST and form.is_valid():
        form.save()
        return redirect('faculty_list')
    return render(request, 'faculty/form.html', {'form': form})

@login_required_decorator
def faculty_edit(request, pk):
    model = Faculty.objects.get(pk=pk)
    form = FacultyForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        return redirect('faculty_list')
    ctx = {
        'form': form,
        'model': model
    }
    return render(request, 'faculty/form.html', ctx)

@login_required_decorator
def faculty_delete(request, pk):
    model = Faculty.objects.get(pk=pk)
    model.delete()
    return redirect('faculty_list')

@login_required_decorator
def faculty_list(request):
    faculties = services.get_faculty()
    print(faculties)
    ctx = {
        "faculties": faculties
    }
    return render(request, 'faculty/list.html', ctx)

#KAFEDRA
@login_required_decorator
def kofedra_create(request):
    form = KofedraForm(request.POST or None)
    if request.POST:
        print(f"POST data: {request.POST}")
        print(f"Form valid: {form.is_valid()}")
        if not form.is_valid():
            print(f"Form errors: {form.errors}")
        if form.is_valid():
            form.save()
            return redirect('kofedra_list')
    ctx = {
        'form': form
    }
    return render(request, 'kafedra/form.html', ctx)

@login_required_decorator
def kofedra_edit(request, pk):
    model = Kofedra.objects.get(pk=pk)
    form = KofedraForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        return redirect('kofedra_list')
    ctx = {
        'form': form,
        'model': model
    }
    return render(request, 'kafedra/form.html', ctx)

@login_required_decorator
def kofedra_delete(request, pk):
    model = Kofedra.objects.get(pk=pk)
    model.delete()
    return redirect('kofedra_list')

@login_required_decorator
def kofedra_list(request):
    kofedras = services.get_kofedra()
    ctx = {
        "kofedras": kofedras
    }
    return render(request, 'kafedra/list.html', ctx)

#SUBJECT
@login_required_decorator
def subject_create(request):
    form = SubjectForm(request.POST or None)
    if request.POST and form.is_valid():
        form.save()
        return redirect('subject_list')
    ctx = {
        'form': form
    }
    return render(request, 'subject/form.html', ctx)

@login_required_decorator
def subject_edit(request, pk):
    model = Subject.objects.get(pk=pk)
    form = SubjectForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        return redirect('subject_list')
    ctx = {
        'form': form,
        'model': model
    }
    return render(request, 'subject/form.html', ctx)

@login_required_decorator
def subject_delete(request, pk):
    model = Subject.objects.get(pk=pk)
    model.delete()
    return redirect('subject_list')

@login_required_decorator
def subject_list(request):
    subjects = services.get_subject()
    ctx = {
        "subjects": subjects
    }
    return render(request, 'subject/list.html', ctx)

#TEACHER
@login_required_decorator
def teacher_create(request):
    form = TeacherForm(request.POST or None)
    if request.POST and form.is_valid():
        form.save()
        return redirect('teacher_list')
    ctx = {
        'form': form
    }
    return render(request, 'teacher/form.html', ctx)

@login_required_decorator
def teacher_edit(request, pk):
    model = Teacher.objects.get(pk=pk)
    form = TeacherForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        return redirect('teacher_list')
    ctx = {
        'form': form,
        'model': model
    }
    return render(request, 'teacher/form.html', ctx)

@login_required_decorator
def teacher_delete(request, pk):
    model = Teacher.objects.get(pk=pk)
    model.delete()
    return redirect('teacher_list')

@login_required_decorator
def teacher_list(request):
    teachers = services.get_teacher()
    ctx = {
        "teachers": teachers
    }
    return render(request, 'teacher/list.html', ctx)

#GROUP
@login_required_decorator
def group_create(request):
    form = GroupForm(request.POST or None)
    if request.POST and form.is_valid():
        form.save()
        return redirect('group_list')
    ctx = {
        'form': form
    }
    return render(request, 'group/form.html', ctx)

@login_required_decorator
def group_edit(request, pk):
    model = Group.objects.get(pk=pk)
    form = GroupForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        return redirect('group_list')
    ctx = {
        'form': form,
        'model': model
    }
    return render(request, 'group/form.html', ctx)

@login_required_decorator
def group_delete(request, pk):
    model = Group.objects.get(pk=pk)
    model.delete()
    return redirect('group_list')

@login_required_decorator
def group_list(request):
    groups = services.get_group()
    ctx = {
        "groups": groups
    }
    return render(request, 'group/list.html', ctx)

#STUDENT
@login_required_decorator
def student_create(request):
    form = StudentForm(request.POST or None)
    if request.POST and form.is_valid():
        form.save()
        return redirect('student_list')
    ctx = {
        'form': form
    }
    return render(request, 'student/form.html', ctx)

@login_required_decorator
def student_edit(request, pk):
    model = Student.objects.get(pk=pk)
    form = StudentForm(request.POST or None, instance=model)
    if request.POST and form.is_valid():
        form.save()
        return redirect('student_list')
    ctx = {
        'form': form,
        'model': model
    }
    return render(request, 'student/form.html', ctx)

@login_required_decorator
def student_delete(request, pk):
    model = Student.objects.get(pk=pk)
    model.delete()
    return redirect('student_list')

@login_required_decorator
def student_list(request):
    students = services.get_student()
    ctx = {
        "students": students
    }
    return render(request, 'student/list.html', ctx)

