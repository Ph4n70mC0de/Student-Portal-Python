from django.contrib import admin
from .models.student_model import StudentModel
from .models.course_model import CourseModel
from .models.grade_model import GradeModel


@admin.register(StudentModel)
class StudentAdmin(admin.ModelAdmin):
    """Admin interface for students."""
    
    list_display = [
        'student_id', 'first_name', 'last_name', 'email', 
        'grade_level', 'is_active', 'created_at'
    ]
    list_filter = ['grade_level', 'is_active', 'created_at']
    search_fields = ['student_id', 'first_name', 'last_name', 'email']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Personal Information', {
            'fields': ('student_id', 'user_id', 'email', 'first_name', 'last_name', 'date_of_birth')
        }),
        ('Academic Information', {
            'fields': ('enrollment_date', 'grade_level', 'courses', 'gpa', 'total_credits')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(CourseModel)
class CourseAdmin(admin.ModelAdmin):
    """Admin interface for courses."""
    
    list_display = [
        'course_code', 'title', 'instructor', 'credits', 
        'max_students', 'current_enrollment', 'is_active'
    ]
    list_filter = ['instructor', 'credits', 'is_active']
    search_fields = ['course_code', 'title', 'instructor']
    readonly_fields = ['created_at', 'updated_at', 'current_enrollment', 'available_slots']
    fieldsets = (
        ('Course Information', {
            'fields': ('course_id', 'course_code', 'title', 'description', 'credits', 'instructor')
        }),
        ('Scheduling', {
            'fields': ('schedule', 'max_students')
        }),
        ('Enrollment', {
            'fields': ('prerequisites', 'enrolled_students')
        }),
        ('Status', {
            'fields': ('is_active',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(GradeModel)
class GradeAdmin(admin.ModelAdmin):
    """Admin interface for grades."""
    
    list_display = [
        'assignment_name', 'student_id', 'course_id', 'grade_type', 
        'score', 'total_points', 'percentage', 'letter_grade', 'date_assigned'
    ]
    list_filter = ['grade_type', 'course_id', 'date_assigned']
    search_fields = ['assignment_name', 'student_id', 'course_id']
    readonly_fields = ['created_at', 'updated_at', 'percentage', 'letter_grade']
    fieldsets = (
        ('Grade Information', {
            'fields': ('grade_id', 'student_id', 'course_id', 'grade_type')
        }),
        ('Assignment Details', {
            'fields': ('assignment_name', 'score', 'total_points', 'date_assigned', 'date_submitted')
        }),
        ('Feedback', {
            'fields': ('feedback',)
        }),
        ('Calculated Fields', {
            'fields': ('percentage', 'letter_grade'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )