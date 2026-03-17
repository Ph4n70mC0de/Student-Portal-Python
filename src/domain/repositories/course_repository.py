from abc import ABC, abstractmethod
from typing import List, Optional
from ..entities.course import Course


class CourseRepository(ABC):
    """Abstract interface for course repository operations."""
    
    @abstractmethod
    def save(self, course: Course) -> None:
        """Save a course to the repository."""
        pass
    
    @abstractmethod
    def find_by_id(self, course_id: str) -> Optional[Course]:
        """Find a course by its ID."""
        pass
    
    @abstractmethod
    def find_by_code(self, course_code: str) -> Optional[Course]:
        """Find a course by its code."""
        pass
    
    @abstractmethod
    def find_all(self) -> List[Course]:
        """Find all courses."""
        pass
    
    @abstractmethod
    def find_by_instructor(self, instructor: str) -> List[Course]:
        """Find all courses by instructor."""
        pass
    
    @abstractmethod
    def delete(self, course_id: str) -> bool:
        """Delete a course by its ID."""
        pass
    
    @abstractmethod
    def enroll_student(self, course_id: str, student_id: str) -> bool:
        """Enroll a student in a course."""
        pass
    
    @abstractmethod
    def unenroll_student(self, course_id: str, student_id: str) -> bool:
        """Unenroll a student from a course."""
        pass
    
    @abstractmethod
    def get_enrolled_students(self, course_id: str) -> List[str]:
        """Get all enrolled students for a course."""
        pass