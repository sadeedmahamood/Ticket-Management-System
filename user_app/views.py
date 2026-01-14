from django.shortcuts import render
from django.shortcuts import redirect, render
from user_app.models import User
from ticket_app.models import Ticket
from django.contrib.auth import login, authenticate, logout

# Create your views here.
def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        role = request.POST.get('role')

        # ✅ Only allow safe roles
        if role not in ['USER', 'AGENT']:
            return redirect('register')

        # if User.objects.filter(email = email).exists():
        #     return render(request, 'registration.html', {'error' : 'email already exist'})
        
        # ✅ Create user correctly (password hashed)
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        # ✅ Assign custom field
        user.role = role
        user.save()

        # ✅ Log user in
        login(request, user)

        return redirect('home')

    return render(request, 'registration.html')

def login_page(request):

    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username = username , password = password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'login.html', {
                'error' : 'invalid email or password'
            })
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('login_page')
        
def home(request):
    if not request.user.is_authenticated:
        return redirect('login_page')
    
    if request.user.role == "USER":
        ticket = Ticket.objects.filter(created_by = request.user)
        return render(request, 'user_home.html', {
            'ticket' : ticket,
        })
    
    if request.user.role == "AGENT":
        ticket = Ticket.objects.filter(assigned_to = request.user)
        return render(request, 'agent_home.html',{
            'ticket' : ticket
        })
    
    if request.user.role == "ADMIN":
        ticket = Ticket.objects.all()
        return render(request, 'admin_ticket_view.html',{
            'tickets' : ticket
        })
    else:
        logout(request)
        return redirect('login_page')