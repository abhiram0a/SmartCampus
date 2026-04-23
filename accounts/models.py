from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    role= models.CharField(max_length=15, blank=True, choices=[('admin','Admin'),('student','Student'),('teacher','Teacher')], default=None)
    
    def __str__(self):
        return self.username