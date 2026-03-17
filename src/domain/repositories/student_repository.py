from abc import ABC, abstractmethod
from typing import List, Optional
from ..entities.student import Student


class StudentRepository(ABC):
    """Abstract interface for student repository operations."""
    
    @abstractmethod
    def save(self, student: Student) -> None:
        """Save a student to the repository."""
        pass
    
    @abstractmethod
    def find_by_id(self, student_id: str) -> Optional[Student]:
        """Find a student by their ID."""
        pass
    
    @abstractmethod
    def find_by_email(self, email: str) -> Optional[Student]:
        """Find a student by their email."""
        pass
    
    @abstractmethod
    def find_all(self) -> List[Student]:
        """Find all students."""
        pass
    
    @abstractmethod
    def delete(self, student_id: str) -> bool:
        """Delete a student by their ID."""
        pass
    
    @abstractmethod
    def update_gpa(self, student_id: str, gpa: float) -> bool:
        """Update a student's GPA."""
        pass
    
    @abstractmethod
    def enroll_in_course(self, student_id: str, course_id: str) -> bool:
        """Enroll a student in a course."""
        pass
    
    @abstractmethod
    def drop_course(self, student_id: str, course_id: str) -> bool:
        """Drop a course for a student."""
        pass