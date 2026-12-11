from django import forms
import portfolio
from .models import *
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

class RegistrationForm(UserCreationForm):


    username = forms.CharField(label="Username",widget=forms.TextInput(
        attrs={
            'class': 'form-control',
            'placeholder': 'Input Username'
        }
    ))  

    email = forms.CharField(label="Email",widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Input Email'
            }
        ))

    password1 = forms.CharField(label="Password",widget=forms.PasswordInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Input password'
            }
        ))
    password2 = forms.CharField(label="Confirm Password",widget=forms.PasswordInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Input confirm  password'
            }
        ))
    class Meta:
        model = User
        fields = ['username','email','password1','password2']


class LoginForm(AuthenticationForm):

    username = forms.CharField(
        label='Username',
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Input Username'
            }
        )
    )

    password = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Input Password'
            }
        )
    )

    class Meta:
        model = User
        fields = ['username', 'password']


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ('__all__')

class PortfolioForm(forms.ModelForm):

    class Meta:
        model = Portfolio

        fields =('__all__')