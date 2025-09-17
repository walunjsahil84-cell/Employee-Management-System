from django.contrib.auth.models import AbstractUser
from django.db import models

class Employee(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    department=models.CharField(max_length=50)
    position=models.CharField(max_length=50)
    joining_date=models.DateField()
    salary=models.DecimalField(max_digits=10,decimal_places=2)

    def __str__(self):
        self.name

# models.py
class MyUser(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('employee', 'Employee'),
    )
    role = models.CharField(max_length=20, choices=[('admin', 'Admin'), ('employee', 'Employee')])
    def __str__(self):
        return self.username
