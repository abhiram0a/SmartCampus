from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    role= models.CharField(max_length=10, blank=False, choices=[('student','Student'),('teacher','Teacher'),('admin','Admin')], default='student')
    
    def __str__(self):
        return self.username