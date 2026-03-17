from django.db import models
from datetime import datetime


class GradeModel(models.Model):
    """Django model for grades."""
    
    GRADE_TYPE_CHOICES = [
        ('assignment', 'Assignment'),
        ('quiz', 'Quiz'),
        ('midterm', 'Midterm'),
        ('final', 'Final'),
        ('project', 'Project'),
        ('participation', 'Participation'),
    ]
    
    grade_id = models.CharField(max_length=100, unique=True)
    student_id = models.CharField(max_length=100)
    course_id = models.CharField(max_length=100)
    grade_type = models.CharField(max_length=20, choices=GRADE_TYPE_CHOICES)
    score = models.DecimalField(max_digits=5, decimal_places=2)
    total_points = models.DecimalField(max_digits=5, decimal_places=2)
    assignment_name = models.CharField(max_length=200)
    date_assigned = models.DateField()
    date_submitted = models.DateField(null=True, blank=True)
    feedback = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'grades'
        ordering = ['-date_assigned', 'assignment_name']
    
    def __str__(self):
        return f"{self.assignment_name} - {self.student_id}"
    
    @property
    def percentage(self):
        """Calculate percentage score."""
        if self.total_points == 0:
            return 0.0
        return (float(self.score) / float(self.total_points)) * 100
    
    @property
    def letter_grade(self):
        """Convert percentage to letter grade."""
        percentage = self.percentage
        if percentage >= 90:
            return 'A'
        elif percentage >= 80:
            return 'B'
        elif percentage >= 70:
            return 'C'
        elif percentage >= 60:
            return 'D'
        else:
            return 'F'