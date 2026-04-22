from django.db import models


class Department(models.Model):
    name=models.CharField(max_length=25, blank=False)
    code=models.CharField(max_length=20, blank=False)
    
    def __str__(self):
        return self.name