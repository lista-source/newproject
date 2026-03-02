# Create your models here. classes
from django.db import models
class Student(models.Model):
    image = models.ImageField(upload_to='students/', blank=True, null=True)
    name = models.CharField(max_length=20)
    course = models.CharField(max_length=50)
    age = models.IntegerField()
    email = models.EmailField()
    date = models.DateField(blank=True, null=True)

    def __str__(self):
        return self.name