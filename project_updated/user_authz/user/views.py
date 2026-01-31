from django.shortcuts import render, redirect, get_object_or_404
from .form import MyUserForm, LoginForm, EventForm
from .models import MyUser, Event
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages


def home(request):
    return render(request, 'home.html')
def birthday_page(request):
    return render(request, 'birthday_page.html')
def marriage_page(request):
    return render(request, 'marriage_page.html')
def sangeet_page(request):
    return render(request, 'sangeet_page.html')

def signup(request):
    if request.user.is_authenticated:
        if request.user.role == 'admin':
            return redirect('admin_home')
        elif request.user.role == 'customer':
            return redirect('customer_home')
    
    if request.method == 'POST':
        userform = MyUserForm(request.POST)
        if userform.is_valid():
            name = userform.cleaned_data['username']
            email = userform.cleaned_data['email']
            phn_no = userform.cleaned_data['phn_no']
            password = userform.cleaned_data['password']
            
            if MyUser.objects.filter(email=email).exists():
                messages.error(request, 'User with this email already exists!')
                return render(request, 'signup.html', {'userform': userform})
            
            if MyUser.objects.filter(phn_no=phn_no).exists():
                messages.error(request, 'User with this phone number already exists!')
                return render(request, 'signup.html', {'userform': userform})
            
            MyUser.objects.create_customer(
                email=email, 
                username=name, 
                phn_no=phn_no, 
                password=password
            )
            
            messages.success(request, 'Account created successfully! Please login.')
            return redirect('login')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        userform = MyUserForm()
    
    return render(request, 'signup.html', {'userform': userform})


def login(request):
    if request.user.is_authenticated:
        if request.user.role == 'admin':
            return redirect('admin_home')
        elif request.user.role == 'customer':
            return redirect('customer_home')
    
    if request.method == 'POST':
        login_form = LoginForm(request.POST)
        if login_form.is_valid():
            email = login_form.cleaned_data['email']
            password = login_form.cleaned_data['password']
            
            user = authenticate(request, email=email, password=password)
            
            if user is not None:
                if user.is_active:
                    auth_login(request, user)
                    
                    if user.role == 'admin':
                        return redirect('admin_home')
                    elif user.role == 'customer':
                        return redirect('customer_home')
                    else:
                        messages.error(request, 'Invalid user role!')
                        auth_logout(request)
                        return redirect('login')
                else:
                    messages.error(request, 'Your account is inactive.')
            else:
                messages.error(request, 'Invalid email or password!')
        else:
            messages.error(request, 'Please enter valid credentials.')
    else:
        login_form = LoginForm()
    
    return render(request, 'login.html', {'login_form': login_form})


@login_required
def logout_view(request):
    username = request.user.username
    auth_logout(request)
    return redirect('home')


@login_required
def customer_home(request):
    if request.user.role != 'customer':
        messages.error(request, 'Access Denied!')
        return redirect('login')
    
    events = Event.objects.filter(customer=request.user)
    return render(request, 'customer_home.html', {'events': events})


@login_required
def book_event(request):
    if request.user.role != 'customer':
        messages.error(request, 'Access Denied!')
        return redirect('login')
    
    if request.method == 'POST':
        event_form = EventForm(request.POST)
        if event_form.is_valid():
            event = event_form.save(commit=False)
            event.customer = request.user
            event.save()
            messages.success(request, 'Event booked successfully!')
            return redirect('customer_home')
        else:
            messages.error(request, 'Please correct the errors.')
    else:
        event_form = EventForm()
    
    return render(request, 'book_event.html', {'event_form': event_form})


@login_required
def view_event(request, event_id):
    if request.user.role != 'customer':
        messages.error(request, 'Access Denied!')
        return redirect('login')
    
    event = get_object_or_404(Event, event_id=event_id, customer=request.user)
    return render(request, 'view_event.html', {'event': event})


@login_required
def delete_event(request, event_id):
    if request.user.role != 'customer':
        messages.error(request, 'Access Denied!')
        return redirect('login')
    
    event = get_object_or_404(Event, event_id=event_id, customer=request.user)
    if request.method == 'POST':
        event.delete()
        messages.success(request, 'Event deleted successfully!')
        return redirect('customer_home')
    return render(request, 'delete_event.html', {'event': event})


@login_required
def admin_home(request):
    if request.user.role != 'admin':
        messages.error(request, 'Access Denied!')
        return redirect('login')
    
    total_events = Event.objects.count()
    pending_events = Event.objects.filter(status='pending').count()
    confirmed_events = Event.objects.filter(status='confirmed').count()
    all_events = Event.objects.all()
    
    context = {
        'total_events': total_events,
        'pending_events': pending_events,
        'confirmed_events': confirmed_events,
        'all_events': all_events,
    }
    return render(request, 'admin_home.html', context)


@login_required
def update_event_status(request, event_id):
    if request.user.role != 'admin':
        messages.error(request, 'Access Denied!')
        return redirect('login')
    
    event = get_object_or_404(Event, event_id=event_id)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in dict(Event.STATUS_CHOICES):
            event.status = new_status
            event.save()
            messages.success(request, f'Status updated to {new_status.upper()}!')
        else:
            messages.error(request, 'Invalid status!')
        return redirect('admin_home')
    
    return render(request, 'update_status.html', {'event': event})


@login_required
def admin_view_event(request, event_id):
    if request.user.role != 'admin':
        messages.error(request, 'Access Denied!')
        return redirect('login')
    
    event = get_object_or_404(Event, event_id=event_id)
    return render(request, 'admin_view_event.html', {'event': event})