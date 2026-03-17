from dataclasses import dataclass
from typing import Optional
from datetime import datetime
from ..commands.create_student_command import CreateStudentCommand
from ..services.student_management_service import StudentManagementService
from ...domain.entities.student import Student
from ...domain.value_objects.email import Email


@dataclass
class CreateStudentUseCase:
    """Use case for creating a new student."""
    
    student_service: StudentManagementService
    
    def execute(self, command: CreateStudentCommand) -> Student:
        """Execute the create student use case."""
        # Validate email format
        email = Email(command.email)
        
        # Check if student already exists
        existing_student = self.student_service.get_student_by_email(email.value)
        if existing_student:
            raise ValueError(f"Student with email {email.value} already exists")
        
        # Create student entity
        student = Student(
            user_id=command.user_id,
            email=email.value,
            first_name=command.first_name,
            last_name=command.last_name,
            date_of_birth=command.date_of_birth,
            student_id=command.student_id,
            enrollment_date=command.enrollment_date,
            grade_level=command.grade_level,
            is_active=True
        )
        
        # Save student
        self.student_service.create_student(student)
        
        return student