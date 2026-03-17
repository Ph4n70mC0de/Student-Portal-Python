from typing import List, Optional
from datetime import datetime
from ...domain.entities.student import Student
from ...domain.repositories.student_repository import StudentRepository


class StudentManagementService:
    """Application service for student management operations."""
    
    def __init__(self, student_repository: StudentRepository):
        self._student_repository = student_repository
    
    def create_student(self, student: Student) -> None:
        """Create a new student."""
        self._student_repository.save(student)
    
    def get_student_by_id(self, student_id: str) -> Optional[Student]:
        """Get a student by their ID."""
        return self._student_repository.find_by_id(student_id)
    
    def get_student_by_email(self, email: str) -> Optional[Student]:
        """Get a student by their email."""
        return self._student_repository.find_by_email(email)
    
    def get_all_students(self) -> List[Student]:
        """Get all students."""
        return self._student_repository.find_all()
    
    def update_student_profile(
        self,
        student_id: str,
        first_name: str,
        last_name: str,
        email: str
    ) -> bool:
        """Update student profile information."""
        student = self._student_repository.find_by_id(student_id)
        if student:
            student.update_profile(first_name, last_name, email)
            self._student_repository.save(student)
            return True
        return False
    
    def deactivate_student(self, student_id: str) -> bool:
        """Deactivate a student account."""
        student = self._student_repository.find_by_id(student_id)
        if student:
            student.deactivate()
            self._student_repository.save(student)
            return True
        return False
    
    def activate_student(self, student_id: str) -> bool:
        """Activate a student account."""
        student = self._student_repository.find_by_id(student_id)
        if student:
            student.activate()
            self._student_repository.save(student)
            return True
        return False
    
    def enroll_student_in_course(self, student_id: str, course_id: str) -> bool:
        """Enroll a student in a course."""
        student = self._student_repository.find_by_id(student_id)
        if student:
            success = self._student_repository.enroll_in_course(student_id, course_id)
            if success:
                student.enroll_in_course(course_id)
                self._student_repository.save(student)
            return success
        return False
    
    def drop_student_from_course(self, student_id: str, course_id: str) -> bool:
        """Drop a course for a student."""
        student = self._student_repository.find_by_id(student_id)
        if student:
            success = self._student_repository.drop_course(student_id, course_id)
            if success:
                student.drop_course(course_id)
                self._student_repository.save(student)
            return success
        return False
    
    def update_student_gpa(self, student_id: str, gpa: float) -> bool:
        """Update a student's GPA."""
        student = self._student_repository.find_by_id(student_id)
        if student:
            student.update_gpa(gpa)
            self._student_repository.update_gpa(student_id, gpa)
            return True
        return False
    
    def delete_student(self, student_id: str) -> bool:
        """Delete a student."""
        return self._student_repository.delete(student_id)