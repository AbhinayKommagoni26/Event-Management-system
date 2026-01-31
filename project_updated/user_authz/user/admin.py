from django.contrib import admin
from .models import MyUser, Event


@admin.register(MyUser)
class MyUserAdmin(admin.ModelAdmin):
    list_display = ['username', 'email', 'role', 'acc_created_at']
    list_filter = ['role', 'is_active']
    search_fields = ['username', 'email']


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['event_type', 'customer', 'venue', 'event_date', 'status', 'created_at']
    list_filter = ['event_type', 'status', 'event_date']
    search_fields = ['venue', 'customer__username', 'customer__email']
    date_hierarchy = 'event_date'