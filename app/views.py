
from django.http import HttpResponse
from .forms import signupform
from .models import Student
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect


def home(request):
    return render(request, 'app/home.html')

def colleges(request):
    college_list = ['SVEW', 'VIT', 'BV Raju']
    return render(request, 'app/colleges.html', {'colleges': college_list})

def students(request):
    student_list = [
        {'sno': 1, 'name': 'Sridevi', 'branch': 'CSE', 'age': 19},
        {'sno': 2, 'name': 'Anu', 'branch': 'ECE', 'age': 17},
        {'sno': 3, 'name': 'Ravi', 'branch': 'EEE', 'age': 20},
        {'sno': 1, 'name': 'Naveen', 'branch': 'CSE', 'age': 19},
        {'sno': 2, 'name': 'Durga', 'branch': 'ECE', 'age': 17},
        {'sno': 3, 'name': 'lahari', 'branch': 'EEE', 'age': 20},
    ]
    return render(request, 'app/students.html', {'students': student_list})

def address(request):
    return render(request, 'app/address.html')


def signup(request):
    if request.method == "POST":
        form = signupform(request.POST)

        if form.is_valid():
            form.save()
            return redirect("app/sucess.html")  # or wherever

    else:
        form = signupform()

    return render(request, "app/signupform.html", {"form": form})

def email_form(request):
    if request.method == "POST":
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        sender_email = request.POST.get('email')

        full_message = f"Message from: {sender_email}\n\n{message}"

        send_mail(
            subject,
            full_message,
            settings.EMAIL_HOST_USER,          
            ['navyasaidurga92@gmail.com'],        
            fail_silently=False,
        )

        return render(request, 'app/email.html', {'msg': 'Email sent successfully'})

    return render(request, 'app/email.html')

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)  
            return redirect('home')
        else:
            return render(request, 'app/login.html', {'error': 'Invalid credentials'})

    return render(request, 'app/login.html')
