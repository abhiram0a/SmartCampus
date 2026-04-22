from django.db import models
from django.conf import settings
from core.models import Department

class Student(models.Model):
    user= models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="student_profile")
    department= models.ForeignKey(Department, on_delete=models.CASCADE)
    year= models.IntegerField()
    semester= models.IntegerField()
    phone= models.CharField(max_length=15)
    address= models.TextField()
    
    from django.db import models
from django.conf import settings
from core.models import Department

class Student(models.Model):
    user= models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="student_profile")
    department= models.ForeignKey(Department, on_delete=models.CASCADE)
    year= models.IntegerField()
    semester= models.IntegerField()
    phone= models.CharField(max_length=15)
    address= models.TextField()
    

    def __str__(self):
        return f"{self.user.username} ({self.department.code})"
    