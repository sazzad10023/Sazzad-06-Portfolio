from django.db import models
from django.contrib.auth.models import  AbstractUser

class User(AbstractUser):
    display_name = models.CharField(max_length=255, null=True)

# Create your models here.

class Portfolio(models.Model):
    name = models.CharField(max_length=100)
    about_me = models.TextField()
    education = models.TextField()
    skills = models.TextField()
    projects = models.TextField()
    experience = models.TextField()
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    address = models.CharField(max_length=255)

    def __str__(self):
        return self.name

class ContactMessage(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField()
    subject = models.CharField(max_length=255)
    message = models.TextField()
    def __str__(self):
        return self.name