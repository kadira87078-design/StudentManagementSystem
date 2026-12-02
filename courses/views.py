from django.contrib import messages
from django.db.models import ProtectedError
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from .forms import CourseForm
from .models import Course


def course_list(request):
    """Display every course in the catalog."""
    courses = Course.objects.all()
    return render(request, 'courses/course_list.html', {'courses': courses})


def course_add(request):
    """Create a course from a validated form submission."""
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            course = form.save()
            messages.success(
                request,
                f'Course "{course.name}" was added successfully.',
            )
            return redirect('courses:courses')
        messages.error(request, 'Please correct the errors below and try again.')
    else:
        form = CourseForm()

    return render(request, 'courses/course_form.html', {'form': form})


@require_http_methods(['GET', 'POST'])
def course_edit(request, pk):
    """Update an existing course."""
    course = get_object_or_404(Course, pk=pk)

    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            course = form.save()
            messages.success(
                request,
                f'Course "{course.name}" was updated successfully.',
            )
            return redirect('courses:courses')
        messages.error(request, 'Please correct the errors below and try again.')
    else:
        form = CourseForm(instance=course)

    context = {
        'form': form,
        'course': course,
    }
    return render(request, 'courses/course_edit.html', context)


@require_http_methods(['GET', 'POST'])
def course_delete(request, pk):
    """Confirm and delete a course that has no enrolled students."""
    course = get_object_or_404(Course, pk=pk)

    if request.method == 'POST':
        course_name = course.name
        try:
            course.delete()
        except ProtectedError:
            messages.error(
                request,
                f'Course "{course_name}" cannot be deleted because it still '
                'has enrolled students. Reassign or remove those students first.',
            )
        else:
            messages.success(
                request,
                f'Course "{course_name}" was deleted successfully.',
            )
        return redirect('courses:courses')

    context = {
        'course': course,
        'student_count': course.students.count(),
    }
    return render(request, 'courses/course_confirm_delete.html', context)
