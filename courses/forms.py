from django import forms

from .models import Course


class CourseForm(forms.ModelForm):
    """Form used to create a course with clear validation feedback."""

    class Meta:
        model = Course
        fields = ('name', 'description')
        labels = {
            'name': 'Course name',
            'description': 'Course description',
        }
        help_texts = {
            'name': 'Choose a clear name. Each course name must be unique.',
            'description': 'Optional. Briefly describe what the course covers.',
        }
        error_messages = {
            'name': {
                'unique': 'A course with this name already exists.',
            },
        }
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'e.g. Introduction to Computer Science',
                'autocomplete': 'off',
                'autofocus': True,
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-textarea',
                'placeholder': 'What will students learn in this course?',
                'rows': 6,
            }),
        }
