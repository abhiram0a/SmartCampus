from django import forms
from .models import *

class TeacherForm(forms.ModelForm):
    class Meta:
        model= Teacher
        fields= ['department', 'phone', 'qualification']
        widgets = {
            'department': forms.TextInput(attrs={'class':'form-control', 'placeholder':'Department'}),
            'phone': forms.TextInput(attrs={'class':'form-control', 'placeholder':'Phone'}),
            'qualification': forms.TextInput(attrs={'class':'form-control', 'placeholder':'Qualification'}),

        }