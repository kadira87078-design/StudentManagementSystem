from django import forms

from .models import Student


class StudentForm(forms.ModelForm):
    """Create a student while reusing the Student model's validation."""

    class Meta:
        model = Student
        fields = ('name', 'email', 'age', 'course')
        labels = {
            'name': 'Name',
            'email': 'Email',
            'age': 'Age',
            'course': 'Course',
        }
        help_texts = {
            'email': 'Each student must have a unique email address.',
            'age': 'Enter an age between 1 and 120.',
            'course': 'Choose one of the courses currently available.',
        }
        error_messages = {
            'email': {
                'unique': 'A student with this email already exists.',
            },
        }
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'student-input',
                'placeholder': 'Full name',
                'autocomplete': 'name',
                'autofocus': True,
            }),
            'email': forms.EmailInput(attrs={
                'class': 'student-input',
                'placeholder': 'student@example.com',
                'autocomplete': 'email',
            }),
            'age': forms.NumberInput(attrs={
                'class': 'student-input',
                'min': 1,
                'max': 120,
                'step': 1,
                'inputmode': 'numeric',
                'placeholder': 'e.g. 20',
            }),
            'course': forms.Select(attrs={
                'class': 'student-select',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['course'].empty_label = 'Select a course'
