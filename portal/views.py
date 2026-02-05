from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .models import Job, Application
from django.db.models import Q


# Home page - list all jobs
def index(request):
    query = request.GET.get('q', '').strip()
    jobs = Job.objects.all()

    if query:
        jobs = jobs.filter(
            Q(title__icontains=query) |
            Q(company__icontains=query) |
            Q(skills__icontains=query) |
            Q(location__icontains=query)
        ).distinct()

    return render(request, 'index.html', {
        'jobs': jobs,
        'query': query
    })


# User registration
def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        User.objects.create_user(username=username, password=password)
        return redirect('login')
    return render(request, 'register.html')


# User login
def user_login(request):
    if request.method == 'POST':
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            return redirect('home')
    return render(request, 'login.html')


# User logout
def user_logout(request):
    logout(request)
    return redirect('login')


# Recruiter posts a job
def post_job(request):
    if request.method == 'POST':
        Job.objects.create(
            recruiter=request.user,
            title=request.POST['title'],
            company=request.POST['company'],
            location=request.POST['location'],
            skills=request.POST['skills'],
            description=request.POST['description']
        )
        return redirect('home')
    return render(request, 'post_job.html')


# Apply for a job - shows a form and saves application
from django.shortcuts import render, get_object_or_404
from .models import Job, Application

def apply_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)

    if request.method == 'POST':
        Application.objects.create(
            job=job,
            applicant=request.user,
            name=request.POST.get('name', ''),
            email=request.POST.get('email', ''),
            phone=request.POST.get('phone', ''),
            college=request.POST.get('college', ''),
            skills=request.POST.get('skills', ''),
            experience=int(request.POST.get('experience', 0)),
            resume=request.FILES['resume'],
            cover_letter=request.POST.get('cover_letter', '')
        )

        return render(request, 'application_success.html', {'job': job})

    return render(request, 'apply_job.html', {'job': job})
