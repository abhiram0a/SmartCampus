from django import forms
from .models import *

class DepartmentForm(forms.ModelForm):
    class Meta:
        model= Department
        fields= ['name', 'code']
        
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Department name'}),
            'code': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Department code'}),   
        }