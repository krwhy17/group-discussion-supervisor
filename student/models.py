from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    group = models.CharField(max_length=100)

    def __str__(self):
        return self.user.username

class TextEntry(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    text = models.TextField()

    def __str__(self):
        return f'{self.student.user.username}: {self.text[:50]}'

class Input_sen(models.Model):
    sen = models.CharField(max_length=100)