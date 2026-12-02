from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from courses.models import Course

from .forms import StudentForm
from .models import Student


def student_list(request):
    """Display every student and their assigned course."""
    students = (
        Student.objects.select_related('course')
        .order_by('name')
    )
    return render(request, 'students/student_list.html', {'students': students})


def student_add(request):
    """Create a student from a validated form submission."""
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save()
            messages.success(
                request,
                f'Student "{student.name}" was added successfully.',
            )
            return redirect('students:students')
        messages.error(request, 'Please correct the errors below and try again.')
    else:
        form = StudentForm()

    context = {
        'form': form,
        'has_courses': Course.objects.exists(),
    }
    return render(request, 'students/student_form.html', context)


@require_http_methods(['GET', 'POST'])
def student_edit(request, pk):
    """Update an existing student."""
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            student = form.save()
            messages.success(
                request,
                f'Student "{student.name}" was updated successfully.',
            )
            return redirect('students:students')
        messages.error(request, 'Please correct the errors below and try again.')
    else:
        form = StudentForm(instance=student)

    context = {
        'form': form,
        'student': student,
    }
    return render(request, 'students/student_edit.html', context)


@require_http_methods(['GET', 'POST'])
def student_delete(request, pk):
    """Confirm and delete an existing student."""
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        student_name = student.name
        student.delete()
        messages.success(
            request,
            f'Student "{student_name}" was deleted successfully.',
        )
        return redirect('students:students')

    return render(
        request,
        'students/student_confirm_delete.html',
        {'student': student},
    )
