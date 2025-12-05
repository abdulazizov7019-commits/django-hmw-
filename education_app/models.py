from django.db import models

# Create your models here.

from django.db import models

class Teacher(models.Model):
    full_name = models.CharField(max_length=255)
    experience_years = models.IntegerField(default=0)
    phone_number = models.CharField(max_length=15, unique=True)
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.full_name

class Course(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration_months = models.IntegerField()
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name='courses')

    def __str__(self):
        return self.name

class Student(models.Model):
    full_name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=15)
    courses = models.ManyToManyField(Course, related_name='students')
    entry_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.full_name