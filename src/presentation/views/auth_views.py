from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.views.decorators.http import require_http_methods
from django.contrib.auth.decorators import login_required
from datetime import datetime
from src.application.services.student_management_service import StudentManagementService
from src.infrastructure.database.repositories.mysql_student_repository import MySQLStudentRepository


@require_http_methods(["GET", "POST"])
def login_view(request):
    """Handle user login."""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'auth/login.html')


@login_required
def logout_view(request):
    """Handle user logout."""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('login')


@require_http_methods(["GET", "POST"])
def register_view(request):
    """Handle student registration."""
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        # Validation
        if password1 != password2:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'auth/register.html')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return render(request, 'auth/register.html')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists.')
            return render(request, 'auth/register.html')

        try:
            # Create Django user
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password1,
                first_name=first_name,
                last_name=last_name
            )

            # Create student record
            student_service = StudentManagementService(MySQLStudentRepository())

            # Generate student ID
            student_id = f"STD{user.id:04d}"

            # Create student entity
            from src.domain.entities.student import Student
            student = Student(
                user_id=user.username,
                email=email,
                first_name=first_name,
                last_name=last_name,
                date_of_birth=datetime.now().date(),
                student_id=student_id,
                enrollment_date=datetime.now().date(),
                grade_level='10th Grade',  # Default grade level
                is_active=True
            )

            student_service.create_student(student)

            messages.success(request, 'Registration successful! You can now log in.')
            return redirect('login')

        except Exception as e:
            messages.error(request, f'Registration failed: {str(e)}')

    return render(request, 'auth/register.html')