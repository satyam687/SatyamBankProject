from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class SignupForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2'] 
        help_texts = {
            'username': None,   # removes the “150 characters or fewer” text
        }
        error_messages = {
            'username': {
                'unique': "This username is already taken. Please choose another.",
            },
        }
