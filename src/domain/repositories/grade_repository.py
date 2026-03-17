from abc import ABC, abstractmethod
from typing import List, Optional
from ..entities.grade import Grade, GradeType


class GradeRepository(ABC):
    """Abstract interface for grade repository operations."""
    
    @abstractmethod
    def save(self, grade: Grade) -> None:
        """Save a grade to the repository."""
        pass
    
    @abstractmethod
    def find_by_id(self, grade_id: str) -> Optional[Grade]:
        """Find a grade by its ID."""
        pass
    
    @abstractmethod
    def find_by_student_and_course(self, student_id: str, course_id: str) -> List[Grade]:
        """Find all grades for a student in a specific course."""
        pass
    
    @abstractmethod
    def find_by_student(self, student_id: str) -> List[Grade]:
        """Find all grades for a student."""
        pass
    
    @abstractmethod
    def find_by_course(self, course_id: str) -> List[Grade]:
        """Find all grades for a course."""
        pass
    
    @abstractmethod
    def find_by_type(self, student_id: str, grade_type: GradeType) -> List[Grade]:
        """Find all grades of a specific type for a student."""
        pass
    
    @abstractmethod
    def delete(self, grade_id: str) -> bool:
        """Delete a grade by its ID."""
        pass
    
    @abstractmethod
    def update_score(self, grade_id: str, score: float, total_points: float) -> bool:
        """Update a grade's score."""
        pass
    
    @abstractmethod
    def add_feedback(self, grade_id: str, feedback: str) -> bool:
        """Add feedback to a grade."""
        pass
    
    @abstractmethod
    def get_average_grade(self, student_id: str, course_id: Optional[str] = None) -> Optional[float]:
        """Get the average grade for a student, optionally filtered by course."""
        pass