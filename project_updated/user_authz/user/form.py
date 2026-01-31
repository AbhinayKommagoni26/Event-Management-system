from django.forms import ModelForm, Form
from django import forms
from .models import MyUser, Event
from django.core.exceptions import ValidationError
from django.utils import timezone


class MyUserForm(ModelForm):
    password_confirm = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': 'Confirm your Password'}),
        label="Confirm Password"
    )
    
    class Meta:
        model = MyUser
        fields = ['username', 'email', 'phn_no', 'password']
        widgets = {
            'username': forms.TextInput(attrs={'placeholder': 'Enter your name'}),
            'password': forms.PasswordInput(attrs={'placeholder': 'Enter your Password'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Enter your Email address'}),
            'phn_no': forms.NumberInput(attrs={'placeholder': 'Enter your phone Number'}),
        }
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if MyUser.objects.filter(email=email).exists():
            raise ValidationError('This email is already registered!')
        return email
    
    def clean_phn_no(self):
        phn_no = self.cleaned_data.get('phn_no')
        if phn_no and len(str(phn_no)) != 10:
            raise ValidationError('Phone number must be 10 digits!')
        if MyUser.objects.filter(phn_no=phn_no).exists():
            raise ValidationError('This phone number is already registered!')
        return phn_no
    
    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        password_confirm = cleaned_data.get('password_confirm')
        
        if password and password_confirm and password != password_confirm:
            raise ValidationError('Passwords do not match!')
        
        return cleaned_data


class LoginForm(Form):
    email = forms.EmailField(
        max_length=250,
        widget=forms.EmailInput(attrs={'placeholder': 'Enter your email'})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': 'Enter your password'})
    )


class EventForm(ModelForm):
    class Meta:
        model = Event
        fields = ['event_type', 'event_style', 'venue', 'event_date', 'description']
        widgets = {
            'event_type': forms.Select(attrs={
                'placeholder': 'Select event type',
                'id': 'event_type'
            }),
            'event_style': forms.Select(attrs={
                'placeholder': 'Select event style',
                'id': 'event_style'
            }),
            'venue': forms.TextInput(attrs={'placeholder': 'Enter venue location'}),
            'event_date': forms.DateInput(attrs={
                'type': 'date', 
                'min': timezone.now().date().isoformat()
            }),
            'description': forms.Textarea(attrs={
                'placeholder': 'Describe your event requirements', 
                'rows': 5
            }),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['event_style'].required = False
    
    def clean_event_date(self):
        event_date = self.cleaned_data.get('event_date')
        if event_date and event_date < timezone.now().date():
            raise ValidationError('Event date cannot be in the past!')
        return event_date