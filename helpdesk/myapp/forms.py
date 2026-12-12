from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import TaskDetail


#LOGIN FORM
class LoginForm(forms.Form):
    username = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-control', }))
    password = forms.CharField(max_length=100, widget=forms.PasswordInput(attrs={'class': 'form-control',}))

#REGISTER FORM
class RegisterForm(UserCreationForm):
    first_name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-control'}))
    last_name = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-control'}))
    username = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-control', }))
    email = forms.EmailField(max_length=100, widget=forms.EmailInput(attrs={'class': 'form-control', }))
    password1 = forms.CharField(max_length=100, widget=forms.PasswordInput(attrs={'class': 'form-control'}))
    password2 = forms.CharField(max_length=100, widget=forms.PasswordInput(attrs={'class': 'form-control'}))
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'username', 'email', 'password1', 'password2')

#TASK DETAILS FORM
class TaskDetailForm(forms.ModelForm):
    TASK_TITLE = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class': 'form-control', }))
    TASK_DUE_DATE = forms.DateTimeField(widget=forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local'}))
    TASK_DESCRIPTION = forms.CharField(max_length=200, widget=forms.TextInput(attrs={'class': 'form-control', }))
  
    class Meta:
        model = TaskDetail
        fields = ('TASK_TITLE', 'TASK_DUE_DATE', 'TASK_DESCRIPTION')