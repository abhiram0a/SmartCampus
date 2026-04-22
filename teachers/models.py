from django.db import models
from django.conf import settings
from core.models import Department


class Teacher(models.Model):
    user= models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="teacher_profile")
    department= models.ForeignKey(Department, on_delete=models.CASCADE)
    phone= models.CharField(max_length=15)
    qualification= models.CharField(max_length=50)
    
    def __str__(self):
        return f"{self.user.username} ({self.department.code})"