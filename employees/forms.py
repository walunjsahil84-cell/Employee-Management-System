from django import forms
from .models import Employee,MyUser

class EmployeeForm(forms.ModelForm):
    class Meta:
        model=Employee
        fields='__all__'

class UserForm(forms.ModelForm):
    class Meta:
        model=MyUser
        fields='__all__'
    
    