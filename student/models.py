from django.db import models

# Create your models here.

class Student(models.Model):
    first_name=models.CharField(max_length=255)
    last_name=models.CharField(max_length=255)
    phone=models.CharField(max_length=255)
    age=models.IntegerField(null=True)

    def __str__(self):
        return f'{self.first_name}'

    

