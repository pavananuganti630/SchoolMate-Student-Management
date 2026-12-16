from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Student
from .forms import StudentForm


# 1. Display all students
def student_list(request):
    students = Student.objects.all().order_by('roll_number')

    search = request.GET.get('search', '')

    if search:
        students = students.filter(
            Q(name__icontains=search) |
            Q(roll_number__icontains=search) |
            Q(student_class__icontains=search)
        )

    return render(request, 'home/student_list.html', {
        'students': students,
        'search': search
    })


# 2. Add student
def student_create(request):
    form = StudentForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('student_list')

    return render(request, 'home/student_form.html', {
        'form': form,
        'title': 'Add New Student'
    })


# 3. Update student
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)

    form = StudentForm(
        request.POST or None,
        instance=student
    )

    if form.is_valid():
        form.save()
        return redirect('student_list')

    return render(request, 'home/student_form.html', {
        'form': form,
        'title': 'Update Student'
    })


# 4. Delete student
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return render(request, 'home/student_confirm_delete.html', {
        'student': student
    })
3