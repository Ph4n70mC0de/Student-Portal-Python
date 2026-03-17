from django.db import models
from django.contrib.auth.models import AbstractUser
from datetime import datetime


class StudentModel(models.Model):
    """Django model for students."""
    
    user_id = models.CharField(max_length=100, unique=True)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    student_id = models.CharField(max_length=50, unique=True)
    enrollment_date = models.DateField()
    grade_level = models.CharField(max_length=20)
    courses = models.JSONField(default=list)  # Store course IDs as JSON
    gpa = models.DecimalField(max_digits=3, decimal_places=2, null=True, blank=True)
    total_credits = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'students'
        ordering = ['last_name', 'first_name']
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.student_id})"