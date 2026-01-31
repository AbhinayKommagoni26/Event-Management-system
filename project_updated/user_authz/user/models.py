from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.core.exceptions import ValidationError
from django.utils import timezone
import uuid
from user.manager import MyUserManager


class MyUser(AbstractBaseUser, PermissionsMixin):
    user_id = models.UUIDField(default=uuid.uuid4, primary_key=True, unique=True)
    username = models.CharField(max_length=150)
    email = models.EmailField(max_length=150, unique=True)
    phn_no = models.PositiveBigIntegerField(unique=True)
    acc_created_at = models.DateTimeField(auto_now_add=True)
    role = models.CharField(max_length=20, choices=[
        ('customer', 'CUSTOMER'),
        ('admin', 'ADMIN')
    ])
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_customer = models.BooleanField(default=False)
    is_admin = models.BooleanField(default=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'phn_no']

    objects = MyUserManager()

    def __str__(self):
        return self.email


def validate_future_date(value):
    """Validate that the date is not in the past"""
    if value < timezone.now().date():
        raise ValidationError('Event date cannot be in the past!')


class Event(models.Model):
    EVENT_TYPES = [
        ('birthday', 'Birthday'),
        ('marriage', 'Marriage'),
        ('sangeet', 'Sangeet'),
        ('other', 'Other'),
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed'),
    ]
    
    BIRTHDAY_STYLES = [
        ('kids_party', 'Kids Birthday Party'),
        ('teenage_bash', 'Teenage Birthday Bash'),
        ('adult_celebration', 'Adult Birthday Celebration'),
        ('surprise_party', 'Surprise Birthday Party'),
        ('garden_party', 'Garden Birthday Party'),
        ('themed_party', 'Themed Birthday Party'),
    ]
    
    MARRIAGE_STYLES = [
        ('traditional', 'Traditional Wedding Ceremony'),
        ('destination', 'Destination Wedding'),
        ('garden', 'Garden Wedding'),
        ('modern', 'Modern Contemporary Wedding'),
        ('palace', 'Royal Palace Wedding'),
        ('intimate', 'Intimate Wedding Ceremony'),
    ]
    
    SANGEET_STYLES = [
        ('traditional', 'Traditional Sangeet Ceremony'),
        ('dj_night', 'DJ Night Sangeet'),
        ('choreographed', 'Choreographed Dance Performance'),
        ('live_music', 'Live Music Sangeet'),
        ('themed', 'Theme-Based Sangeet'),
        ('outdoor', 'Outdoor Sangeet Celebration'),
    ]
    
    event_id = models.UUIDField(default=uuid.uuid4, primary_key=True, unique=True)
    customer = models.ForeignKey(MyUser, on_delete=models.CASCADE, related_name='events')
    event_type = models.CharField(max_length=20, choices=EVENT_TYPES)
    event_style = models.CharField(max_length=50, blank=True, null=True)
    venue = models.CharField(max_length=300)
    event_date = models.DateField(validators=[validate_future_date])
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.event_type} - {self.customer.username} - {self.event_date}"
    
    def clean(self):
        if self.event_date and self.event_date < timezone.now().date():
            raise ValidationError({'event_date': 'Event date cannot be in the past!'})