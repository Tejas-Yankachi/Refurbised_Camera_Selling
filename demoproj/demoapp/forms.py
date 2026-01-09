from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import ContactMessage


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "subject", "message"]
        widgets = {
            "message": forms.Textarea(attrs={"rows": 4}),
        }


class PuzzleLoginForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput())
    puzzle_token = forms.CharField(widget=forms.HiddenInput())

    def clean_puzzle_token(self):
        token = self.cleaned_data.get("puzzle_token")
        if token != "solved":
            raise forms.ValidationError("Complete the puzzle to continue.")
        return token


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    puzzle_token = forms.CharField(widget=forms.HiddenInput())

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2", "puzzle_token")

    def clean_puzzle_token(self):
        token = self.cleaned_data.get("puzzle_token")
        if token != "solved":
            raise forms.ValidationError("Complete the puzzle to continue.")
        return token

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data.get("email")
        if commit:
            user.save()
        return user

