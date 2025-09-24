from django.db import models
from datetime import datetime
from django.contrib.auth.models import User, AbstractUser
from django.conf import settings
from django_ckeditor_5.fields import CKEditor5Field
# Create your models here.

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    profile_name=models.CharField(max_length=100, blank=True, null=True)
    
    def __str__(self):
        return self.profile_name or self.user.username
    
class Note(models.Model):
    PAGE_TYPE_CHOICES = [
        ("todo", "To-Do List"),
        ("project", "Project Planner"),
        ("journal", "Journal"),
        ("reading", "Reading List"),
        ("job", "Job Applications Tracker"),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    title = models.CharField(max_length=200)
    content = CKEditor5Field('Text', config_name="default")
    page_type = models.CharField(max_length=20, choices=PAGE_TYPE_CHOICES, default="todo")
    created_at = models.DateTimeField(default=datetime.now, blank=True)
    updated_at = models.DateTimeField(default=datetime.now, blank=True)
    last_viewed_at = models.DateTimeField(null=True, blank=True)
    cover_photo = models.ImageField(upload_to='cover_images/', null=True, blank=True)
    
    
    def __str__(self):
        return self.title
    
    def get_page_type_display_name(self):
        return dict(self.PAGE_TYPE_CHOICES).get(self.page_type, self.page_type)
    