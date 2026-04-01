from django import forms
from django.forms import ModelForm
from feedback.models import Student, Feedback


# Student Registration Form
class MemberForm(ModelForm):
    password = forms.CharField(widget=forms.PasswordInput())

    class Meta:
        model = Student
        fields = '__all__'


# OTP Form (for verification)
class OTPForm(forms.Form):
    otp = forms.CharField(
        label='Enter OTP',
        max_length=6,
        widget=forms.TextInput(attrs={'autocomplete': 'off'})
    )


# Change Password Form
class ChangePasswordForm(forms.Form):
    current_password = forms.CharField(
        label='Current Password',
        widget=forms.PasswordInput()
    )
    new_password = forms.CharField(
        label='New Password',
        widget=forms.PasswordInput()
    )
    confirm_new_password = forms.CharField(
        label='Confirm New Password',
        widget=forms.PasswordInput()
    )


# Feedback Form
class FeedbackForm(ModelForm):
    class Meta:
        model = Feedback
        fields = ['tname', 'sname', 'dept', 'feedback_text', 'rating']