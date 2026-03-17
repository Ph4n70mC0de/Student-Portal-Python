from django.core.management.base import BaseCommand
from datetime import datetime, date
from src.infrastructure.database.models.student_model import StudentModel
from src.infrastructure.database.models.course_model import CourseModel
from src.infrastructure.database.models.grade_model import GradeModel


class Command(BaseCommand):
    help = 'Create sample data for testing the student portal'
    
    def handle(self, *args, **options):
        self.stdout.write('Creating sample data...')
        
        # Create sample students
        students_data = [
            {
                'user_id': 'user_001',
                'email': 'john.doe@example.com',
                'first_name': 'John',
                'last_name': 'Doe',
                'date_of_birth': date(2003, 5, 15),
                'student_id': 'STD001',
                'enrollment_date': date(2023, 9, 1),
                'grade_level': '10th Grade',
                'courses': ['CSE101', 'MATH201', 'ENG101'],
                'gpa': 3.7,
                'total_credits': 12
            },
            {
                'user_id': 'user_002',
                'email': 'jane.smith@example.com',
                'first_name': 'Jane',
                'last_name': 'Smith',
                'date_of_birth': date(2004, 3, 22),
                'student_id': 'STD002',
                'enrollment_date': date(2023, 9, 1),
                'grade_level': '11th Grade',
                'courses': ['CSE102', 'MATH202', 'SCI101'],
                'gpa': 3.9,
                'total_credits': 15
            }
        ]
        
        for student_data in students_data:
            student, created = StudentModel.objects.get_or_create(
                student_id=student_data['student_id'],
                defaults=student_data
            )
            if created:
                self.stdout.write(f'Created student: {student.full_name}')
            else:
                self.stdout.write(f'Student already exists: {student.full_name}')
        
        # Create sample courses
        courses_data = [
            {
                'course_id': 'CSE101',
                'course_code': 'CSE101',
                'title': 'Introduction to Computer Science',
                'description': 'Basic programming concepts and algorithms',
                'credits': 3,
                'instructor': 'Dr. Alice Johnson',
                'max_students': 30,
                'schedule': 'Mon/Wed 9:00-10:30 AM',
                'prerequisites': [],
                'enrolled_students': ['STD001']
            },
            {
                'course_id': 'CSE102',
                'course_code': 'CSE102',
                'title': 'Data Structures and Algorithms',
                'description': 'Advanced data structures and algorithm analysis',
                'credits': 4,
                'instructor': 'Dr. Bob Wilson',
                'max_students': 25,
                'schedule': 'Tue/Thu 2:00-3:30 PM',
                'prerequisites': ['CSE101'],
                'enrolled_students': ['STD002']
            },
            {
                'course_id': 'MATH201',
                'course_code': 'MATH201',
                'title': 'Calculus I',
                'description': 'Introduction to differential and integral calculus',
                'credits': 4,
                'instructor': 'Prof. Carol Brown',
                'max_students': 35,
                'schedule': 'Mon/Wed/Fri 10:00-11:00 AM',
                'prerequisites': [],
                'enrolled_students': ['STD001']
            }
        ]
        
        for course_data in courses_data:
            course, created = CourseModel.objects.get_or_create(
                course_code=course_data['course_code'],
                defaults=course_data
            )
            if created:
                self.stdout.write(f'Created course: {course.title}')
            else:
                self.stdout.write(f'Course already exists: {course.title}')
        
        # Create sample grades
        grades_data = [
            {
                'grade_id': 'GRD001',
                'student_id': 'STD001',
                'course_id': 'CSE101',
                'grade_type': 'assignment',
                'score': 85.0,
                'total_points': 100.0,
                'assignment_name': 'Homework 1',
                'date_assigned': date(2023, 9, 5),
                'date_submitted': date(2023, 9, 10),
                'feedback': 'Good work, but needs more comments in code.'
            },
            {
                'grade_id': 'GRD002',
                'student_id': 'STD001',
                'course_id': 'CSE101',
                'grade_type': 'quiz',
                'score': 92.0,
                'total_points': 100.0,
                'assignment_name': 'Quiz 1',
                'date_assigned': date(2023, 9, 12),
                'date_submitted': date(2023, 9, 12),
                'feedback': 'Excellent understanding of concepts.'
            },
            {
                'grade_id': 'GRD003',
                'student_id': 'STD002',
                'course_id': 'CSE102',
                'grade_type': 'midterm',
                'score': 88.0,
                'total_points': 100.0,
                'assignment_name': 'Midterm Exam',
                'date_assigned': date(2023, 10, 15),
                'date_submitted': date(2023, 10, 15),
                'feedback': 'Strong performance on algorithms.'
            }
        ]
        
        for grade_data in grades_data:
            grade, created = GradeModel.objects.get_or_create(
                grade_id=grade_data['grade_id'],
                defaults=grade_data
            )
            if created:
                self.stdout.write(f'Created grade: {grade.assignment_name}')
            else:
                self.stdout.write(f'Grade already exists: {grade.assignment_name}')
        
        self.stdout.write(
            self.style.SUCCESS('Sample data creation completed successfully!')
        )