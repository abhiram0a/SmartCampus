from django import forms
from .models import *

class StudentForm(forms.ModelForm):
    class Meta:
        model= Student
        fields= ['department', 'year', 'semester', 'phone', 'address']
        
        widgets = {
            'department': forms.Select(attrs={'class': 'form-control'}),
            'year': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Year (e.g., 1, 2, 3)'}),
            'semester': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Semester (e.g., 1-8)'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone number'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Address', 'rows': 3}),
        }