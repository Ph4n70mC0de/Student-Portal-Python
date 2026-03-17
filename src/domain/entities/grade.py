from enum import Enum
from typing import Optional
from datetime import datetime


class GradeType(Enum):
    """Enumeration for different types of grades."""
    ASSIGNMENT = "assignment"
    QUIZ = "quiz"
    MIDTERM = "midterm"
    FINAL = "final"
    PROJECT = "project"
    PARTICIPATION = "participation"


class Grade:
    """Grade entity representing a student's grade in a course."""
    
    def __init__(
        self,
        grade_id: str,
        student_id: str,
        course_id: str,
        grade_type: GradeType,
        score: float,
        total_points: float,
        assignment_name: str,
        date_assigned: datetime,
        date_submitted: Optional[datetime] = None,
        feedback: Optional[str] = None
    ):
        self._grade_id = grade_id
        self._student_id = student_id
        self._course_id = course_id
        self._grade_type = grade_type
        self._score = score
        self._total_points = total_points
        self._assignment_name = assignment_name
        self._date_assigned = date_assigned
        self._date_submitted = date_submitted
        self._feedback = feedback
        self._created_at = datetime.now()
        self._updated_at = datetime.now()
    
    @property
    def grade_id(self) -> str:
        return self._grade_id
    
    @property
    def student_id(self) -> str:
        return self._student_id
    
    @property
    def course_id(self) -> str:
        return self._course_id
    
    @property
    def grade_type(self) -> GradeType:
        return self._grade_type
    
    @property
    def score(self) -> float:
        return self._score
    
    @property
    def total_points(self) -> float:
        return self._total_points
    
    @property
    def assignment_name(self) -> str:
        return self._assignment_name
    
    @property
    def date_assigned(self) -> datetime:
        return self._date_assigned
    
    @property
    def date_submitted(self) -> Optional[datetime]:
        return self._date_submitted
    
    @property
    def feedback(self) -> Optional[str]:
        return self._feedback
    
    @property
    def percentage(self) -> float:
        """Calculate percentage score."""
        if self._total_points == 0:
            return 0.0
        return (self._score / self._total_points) * 100
    
    @property
    def letter_grade(self) -> str:
        """Convert percentage to letter grade."""
        percentage = self.percentage
        if percentage >= 90:
            return 'A'
        elif percentage >= 80:
            return 'B'
        elif percentage >= 70:
            return 'C'
        elif percentage >= 60:
            return 'D'
        else:
            return 'F'
    
    @property
    def created_at(self) -> datetime:
        return self._created_at
    
    @property
    def updated_at(self) -> datetime:
        return self._updated_at
    
    def update_score(self, score: float, total_points: float) -> None:
        """Update the grade score."""
        self._score = score
        self._total_points = total_points
        self._updated_at = datetime.now()
    
    def add_feedback(self, feedback: str) -> None:
        """Add feedback to the grade."""
        self._feedback = feedback
        self._updated_at = datetime.now()
    
    def mark_submitted(self, date_submitted: Optional[datetime] = None) -> None:
        """Mark the assignment as submitted."""
        if date_submitted is None:
            date_submitted = datetime.now()
        self._date_submitted = date_submitted
        self._updated_at = datetime.now()
    
    def to_dict(self) -> dict:
        """Convert grade to dictionary for serialization."""
        return {
            'grade_id': self.grade_id,
            'student_id': self.student_id,
            'course_id': self.course_id,
            'grade_type': self.grade_type.value,
            'score': self.score,
            'total_points': self.total_points,
            'percentage': self.percentage,
            'letter_grade': self.letter_grade,
            'assignment_name': self.assignment_name,
            'date_assigned': self.date_assigned.isoformat(),
            'date_submitted': self.date_submitted.isoformat() if self.date_submitted else None,
            'feedback': self.feedback,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
        }