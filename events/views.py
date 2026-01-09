from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.admin.views.decorators import staff_member_required
from .models import Event, Registration, StudentProfile

def home(request):
    return render(request, 'events/home.html')

def about(request):
    return render(request, 'events/about.html')

def event_list(request):
    events = Event.objects.all()
    return render(request, 'events/events_list.html', {'events': events})

def student_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'events/login.html', {'error': 'Invalid credentials'})
    return render(request, 'events/login.html')

def student_logout(request):
    logout(request)
    return redirect('login')

def student_register(request):
    if request.method == 'POST':
        full_name = request.POST['full_name']
        phone = request.POST['phone']
        sport = request.POST['sport']
        username = request.POST['username']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            return render(request, 'events/student_register.html', {
                'error': 'Username already exists'
            })

        user = User.objects.create_user(username=username, password=password)

        StudentProfile.objects.create(
            user=user,
            full_name=full_name,
            phone=phone,
            sport_interest=sport
        )

        return redirect('login')

    return render(request, 'events/student_register.html')

# 🔴 YAHI CHANGE HAI
@login_required(login_url='login')
def dashboard(request):
    events = Event.objects.all()
    return render(request, 'events/dashboard.html', {'events': events})

@login_required(login_url='login')
def register_event(request, event_id):
    event = Event.objects.get(id=event_id)

    # same event dobara register na ho
    if not Registration.objects.filter(user=request.user, event=event).exists():
        Registration.objects.create(
            user=request.user,
            event=event
        )

    return redirect('dashboard')
@staff_member_required(login_url='/admin/login/')
def admin_dashboard(request):
    registrations = Registration.objects.select_related('user', 'event')
    return render(request, 'events/admin_dashboard.html', {
        'registrations': registrations
    })

