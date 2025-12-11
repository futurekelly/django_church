# accounts/forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'password1', 'password2', 'profile_picture', 'bio', 'phone')

class ProfileEditForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ('profile_picture', 'bio', 'phone')