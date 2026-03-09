from django.db import models
class Employees(models.Model):
    name=models.CharField(max_length=100)
    age=models.CharField(max_length=2)
    email=models.EmailField()
    phone=models.CharField(max_length=15)
    department=models.CharField(max_length=100)
    

    def __str__(self):
        return self.name

# Create your models here.
