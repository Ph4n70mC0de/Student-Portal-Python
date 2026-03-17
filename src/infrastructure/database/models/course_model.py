from django.db import models
from datetime import datetime


class CourseModel(models.Model):
    """Django model for courses."""
    
    course_id = models.CharField(max_length=100, unique=True)
    course_code = models.CharField(max_length=20, unique=True)
    title = models.CharField(max_length=200)
    description = models.TextField()
    credits = models.IntegerField()
    instructor = models.CharField(max_length=100)
    max_students = models.IntegerField()
    schedule = models.CharField(max_length=200)
    prerequisites = models.JSONField(default=list)  # Store course IDs as JSON
    enrolled_students = models.JSONField(default=list)  # Store student IDs as JSON
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'courses'
        ordering = ['course_code']
    
    def __str__(self):
        return f"{self.course_code} - {self.title}"
    
    @property
    def current_enrollment(self):
        """Get current enrollment count."""
        return len(self.enrolled_students)
    
    @property
    def available_slots(self):
        """Get available slots."""
        return self.max_students - len(self.enrolled_students)