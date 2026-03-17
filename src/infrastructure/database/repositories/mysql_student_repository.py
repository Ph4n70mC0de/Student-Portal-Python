from typing import List, Optional
from datetime import datetime
from ...models.student_model import StudentModel
from ....domain.entities.student import Student
from ....domain.repositories.student_repository import StudentRepository


class MySQLStudentRepository(StudentRepository):
    """MySQL implementation of StudentRepository."""
    
    def save(self, student: Student) -> None:
        """Save a student to the database."""
        student_model, created = StudentModel.objects.get_or_create(
            user_id=student.user_id,
            defaults={
                'email': student.email,
                'first_name': student.first_name,
                'last_name': student.last_name,
                'date_of_birth': student.date_of_birth,
                'student_id': student.student_id,
                'enrollment_date': student.enrollment_date,
                'grade_level': student.grade_level,
                'courses': student.courses,
                'gpa': student.gpa,
                'total_credits': student.total_credits,
                'is_active': student.is_active,
            }
        )
        
        if not created:
            # Update existing record
            student_model.email = student.email
            student_model.first_name = student.first_name
            student_model.last_name = student.last_name
            student_model.date_of_birth = student.date_of_birth
            student_model.student_id = student.student_id
            student_model.enrollment_date = student.enrollment_date
            student_model.grade_level = student.grade_level
            student_model.courses = student.courses
            student_model.gpa = student.gpa
            student_model.total_credits = student.total_credits
            student_model.is_active = student.is_active
            student_model.save()
    
    def find_by_id(self, student_id: str) -> Optional[Student]:
        """Find a student by their ID."""
        try:
            student_model = StudentModel.objects.get(student_id=student_id)
            return self._map_to_entity(student_model)
        except StudentModel.DoesNotExist:
            return None
    
    def find_by_email(self, email: str) -> Optional[Student]:
        """Find a student by their email."""
        try:
            student_model = StudentModel.objects.get(email=email)
            return self._map_to_entity(student_model)
        except StudentModel.DoesNotExist:
            return None
    
    def find_all(self) -> List[Student]:
        """Find all students."""
        student_models = StudentModel.objects.all()
        return [self._map_to_entity(model) for model in student_models]
    
    def delete(self, student_id: str) -> bool:
        """Delete a student by their ID."""
        try:
            student_model = StudentModel.objects.get(student_id=student_id)
            student_model.delete()
            return True
        except StudentModel.DoesNotExist:
            return False
    
    def update_gpa(self, student_id: str, gpa: float) -> bool:
        """Update a student's GPA."""
        try:
            student_model = StudentModel.objects.get(student_id=student_id)
            student_model.gpa = gpa
            student_model.save()
            return True
        except StudentModel.DoesNotExist:
            return False
    
    def enroll_in_course(self, student_id: str, course_id: str) -> bool:
        """Enroll a student in a course."""
        try:
            student_model = StudentModel.objects.get(student_id=student_id)
            if course_id not in student_model.courses:
                student_model.courses.append(course_id)
                student_model.save()
                return True
            return False
        except StudentModel.DoesNotExist:
            return False
    
    def drop_course(self, student_id: str, course_id: str) -> bool:
        """Drop a course for a student."""
        try:
            student_model = StudentModel.objects.get(student_id=student_id)
            if course_id in student_model.courses:
                student_model.courses.remove(course_id)
                student_model.save()
                return True
            return False
        except StudentModel.DoesNotExist:
            return False
    
    def _map_to_entity(self, student_model: StudentModel) -> Student:
        """Map Django model to domain entity."""
        student = Student(
            user_id=student_model.user_id,
            email=student_model.email,
            first_name=student_model.first_name,
            last_name=student_model.last_name,
            date_of_birth=student_model.date_of_birth,
            student_id=student_model.student_id,
            enrollment_date=student_model.enrollment_date,
            grade_level=student_model.grade_level,
            is_active=student_model.is_active
        )
        
        # Set private attributes directly to preserve state
        student._courses = student_model.courses
        student._gpa = float(student_model.gpa) if student_model.gpa else None
        student._total_credits = student_model.total_credits
        student._created_at = student_model.created_at
        student._updated_at = student_model.updated_at
        
        return student