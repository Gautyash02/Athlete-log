from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

from .models import AthleteLog, Profile


# -------------------------
# Register Form
# -------------------------
class RegisterForm(UserCreationForm):

    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            "class": "form-control",
            "placeholder": "Email",
        })
    )

    class Meta:
        model = User

        fields = [
            "username",
            "email",
            "password1",
            "password2",
        ]

        widgets = {
            "username": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Username",
            })
        }


# -------------------------
# Athlete Log Form
# -------------------------
class AthleteLogForm(forms.ModelForm):

    class Meta:

        model = AthleteLog

        fields = [
            "sleep_hours",
            "weight",
            "calories",
            "water",
            "food_intake",
            "workout_plan",
        ]

        widgets = {

            "sleep_hours": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Sleep Hours",
            }),

            "weight": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Weight (kg)",
            }),

            "calories": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Calories",
            }),

            "water": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Water Intake (Liters)",
                "step": "0.1",
            }),

            "food_intake": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
                "placeholder": "Food Intake",
            }),

            "workout_plan": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
                "placeholder": "Workout Plan",
            }),

        }


# -------------------------
# Update User
# -------------------------
class UserUpdateForm(forms.ModelForm):

    class Meta:

        model = User

        fields = [
            "username",
            "email",
        ]

        widgets = {

            "username": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Username",
            }),

            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "Email",
            }),

        }


# -------------------------
# Update Profile
# -------------------------
class ProfileUpdateForm(forms.ModelForm):

    class Meta:

        model = Profile

        fields = [
            "image",
            "calorie_goal",
            "water_goal",
            "sleep_goal",
        ]

        widgets = {

            "image": forms.ClearableFileInput(attrs={
                "class": "form-control",
            }),

            "calorie_goal": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Daily Calories Goal",
            }),

            "water_goal": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Daily Water Goal (L)",
                "step": "0.1",
            }),

            "sleep_goal": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Daily Sleep Goal (hrs)",
                "step": "0.1",
            }),

        }