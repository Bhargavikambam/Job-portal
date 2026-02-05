from django.db import models
from django.contrib.auth.models import User

class Job(models.Model):
    recruiter = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    company = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    skills = models.CharField(max_length=200)
    description = models.TextField()
    posted_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Application(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    applicant = models.ForeignKey(User, on_delete=models.CASCADE)

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    college = models.CharField(max_length=150)
    skills = models.TextField()
    experience = models.IntegerField(default=0)  # years

    resume = models.FileField(upload_to='resumes/')
    cover_letter = models.TextField(blank=True)

    applied_at = models.DateTimeField(auto_now_add=True)
