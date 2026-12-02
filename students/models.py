from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from courses.models import Course


class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    age = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(120)]
    )
    course = models.ForeignKey(
        Course,
        on_delete=models.PROTECT,
        related_name='students',
    )

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name

