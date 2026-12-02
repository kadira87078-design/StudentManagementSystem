
from django.shortcuts import render

from courses.models import Course
from students.models import Student


def home(request):
    student_count = Student.objects.count()
    course_count = Course.objects.count()
    recent_students = (
        Student.objects.select_related('course')
        .order_by('-id')[:5]
    )

    context = {
        'student_count': student_count,
        'course_count': course_count,
        'recent_students': recent_students,
    }
    return render(request, 'dashboard.html', context)

