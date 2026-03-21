from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from datetime import datetime
from src.application.services.student_management_service import StudentManagementService
from src.infrastructure.database.repositories.mysql_student_repository import MySQLStudentRepository
from src.infrastructure.database.repositories.mysql_course_repository import MySQLCourseRepository
from src.infrastructure.database.repositories.mysql_grade_repository import MySQLGradeRepository


@login_required
def dashboard(request):
    """Student dashboard view."""
    student_service = StudentManagementService(MySQLStudentRepository())
    course_service = MySQLCourseRepository()
    grade_service = MySQLGradeRepository()

    # Get student by username (user_id)
    student = student_service.get_student_by_id(request.user.username)

    if not student:
        messages.error(request, 'Student profile not found.')
        return redirect('login')

    # Get enrolled courses
    enrolled_courses = []
    for course_id in student.courses:
        course = course_service.find_by_id(course_id)
        if course:
            enrolled_courses.append(course)

    # Get recent grades
    recent_grades = grade_service.find_by_student(request.user.username)[:5]

    # Calculate statistics
    total_credits = student.total_credits
    gpa = student.gpa

    context = {
        'student': student,
        'enrolled_courses': enrolled_courses,
        'recent_grades': recent_grades,
        'total_credits': total_credits,
        'gpa': gpa,
        'course_count': len(enrolled_courses),
    }

    return render(request, 'student/dashboard.html', context)


@login_required
def profile_view(request):
    """Student profile view."""
    student_service = StudentManagementService(MySQLStudentRepository())

    student = student_service.get_student_by_id(request.user.username)

    if not student:
        messages.error(request, 'Student profile not found.')
        return redirect('dashboard')

    context = {
        'student': student,
    }

    return render(request, 'student/profile.html', context)


@login_required
def update_profile(request):
    """Update student profile."""
    if request.method == 'POST':
        student_service = StudentManagementService(MySQLStudentRepository())

        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')

        success = student_service.update_student_profile(
            request.user.username, first_name, last_name, email
        )

        if success:
            messages.success(request, 'Profile updated successfully.')
            # Update Django user as well
            user = request.user
            user.first_name = first_name
            user.last_name = last_name
            user.email = email
            user.save()
        else:
            messages.error(request, 'Failed to update profile.')

    return redirect('profile')


@login_required
def courses_view(request):
    """View all available courses."""
    course_service = MySQLCourseRepository()

    # Get all active courses
    all_courses = course_service.find_all()

    # Get student's enrolled courses
    student_service = StudentManagementService(MySQLStudentRepository())
    student = student_service.get_student_by_id(request.user.username)

    enrolled_course_ids = student.courses if student else []

    context = {
        'courses': all_courses,
        'enrolled_course_ids': enrolled_course_ids,
    }

    return render(request, 'student/courses.html', context)


@login_required
def enroll_course(request, course_id):
    """Enroll student in a course."""
    student_service = StudentManagementService(MySQLStudentRepository())
    course_service = MySQLCourseRepository()

    # Check if course exists and is active
    course = course_service.find_by_id(course_id)
    if not course or not course.is_active:
        messages.error(request, 'Course not found or not available.')
        return redirect('courses')

    # Check if student already enrolled
    student = student_service.get_student_by_id(request.user.username)
    if not student:
        messages.error(request, 'Student profile not found.')
        return redirect('courses')

    if course_id in student.courses:
        messages.info(request, 'You are already enrolled in this course.')
        return redirect('courses')

    # Check course capacity
    if course.available_slots <= 0:
        messages.error(request, 'Course is full.')
        return redirect('courses')

    # Enroll student
    success = student_service.enroll_student_in_course(request.user.username, course_id)

    if success:
        # Also enroll in course model
        course_service.enroll_student(course_id, request.user.username)
        messages.success(request, f'Successfully enrolled in {course.title}.')
    else:
        messages.error(request, 'Failed to enroll in course.')

    return redirect('courses')


@login_required
def drop_course(request, course_id):
    """Drop a course."""
    student_service = StudentManagementService(MySQLStudentRepository())
    course_service = MySQLCourseRepository()

    # Check if student is enrolled
    student = student_service.get_student_by_id(request.user.username)
    if not student or course_id not in student.courses:
        messages.error(request, 'You are not enrolled in this course.')
        return redirect('courses')

    # Drop course
    success = student_service.drop_student_from_course(request.user.username, course_id)

    if success:
        # Also unenroll from course model
        course_service.unenroll_student(course_id, request.user.username)
        messages.success(request, 'Successfully dropped the course.')
    else:
        messages.error(request, 'Failed to drop course.')

    return redirect('courses')


@login_required
def grades_view(request):
    """View student grades."""
    grade_service = MySQLGradeRepository()
    course_service = MySQLCourseRepository()

    # Get all grades for the student
    all_grades = grade_service.find_by_student(request.user.username)

    # Group grades by course
    grades_by_course = {}
    for grade in all_grades:
        course = course_service.find_by_id(grade.course_id)
        course_name = course.title if course else grade.course_id

        if course_name not in grades_by_course:
            grades_by_course[course_name] = []
        grades_by_course[course_name].append(grade)

    # Calculate course averages
    course_averages = {}
    for course_name, grades in grades_by_course.items():
        total_score = sum(grade.score for grade in grades)
        total_points = sum(grade.total_points for grade in grades)
        average = (total_score / total_points * 100) if total_points > 0 else 0
        course_averages[course_name] = round(average, 2)

    context = {
        'grades_by_course': grades_by_course,
        'course_averages': course_averages,
        'total_courses': len(grades_by_course),
    }

    return render(request, 'student/grades.html', context)


@login_required
def course_detail(request, course_id):
    """View course details and student's grades in that course."""
    course_service = MySQLCourseRepository()
    grade_service = MySQLGradeRepository()

    course = course_service.find_by_id(course_id)
    if not course:
        messages.error(request, 'Course not found.')
        return redirect('courses')

    # Get student's grades in this course
    student_grades = grade_service.find_by_student_and_course(
        request.user.username, course_id
    )

    # Calculate course average
    total_score = sum(grade.score for grade in student_grades)
    total_points = sum(grade.total_points for grade in student_grades)
    course_average = (total_score / total_points * 100) if total_points > 0 else 0

    context = {
        'course': course,
        'grades': student_grades,
        'course_average': round(course_average, 2),
    }

    return render(request, 'student/course_detail.html', context)