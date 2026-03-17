from typing import List, Optional
from datetime import datetime
from .user import User


class Student(User):
    """Student entity representing a student in the portal."""
    
    def __init__(
        self,
        user_id: str,
        email: str,
        first_name: str,
        last_name: str,
        date_of_birth: datetime,
        student_id: str,
        enrollment_date: datetime,
        grade_level: str,
        is_active: bool = True
    ):
        super().__init__(user_id, email, first_name, last_name, date_of_birth, is_active)
        self._student_id = student_id
        self._enrollment_date = enrollment_date
        self._grade_level = grade_level
        self._courses: List[str] = []  # List of course IDs
        self._gpa: Optional[float] = None
        self._total_credits: int = 0
    
    @property
    def student_id(self) -> str:
        return self._student_id
    
    @property
    def enrollment_date(self) -> datetime:
        return self._enrollment_date
    
    @property
    def grade_level(self) -> str:
        return self._grade_level
    
    @property
    def courses(self) -> List[str]:
        return self._courses.copy()
    
    @property
    def gpa(self) -> Optional[float]:
        return self._gpa
    
    @property
    def total_credits(self) -> int:
        return self._total_credits
    
    def enroll_in_course(self, course_id: str) -> None:
        """Enroll student in a course."""
        if course_id not in self._courses:
            self._courses.append(course_id)
            self._updated_at = datetime.now()
    
    def drop_course(self, course_id: str) -> bool:
        """Drop a course from student's enrollment."""
        if course_id in self._courses:
            self._courses.remove(course_id)
            self._updated_at = datetime.now()
            return True
        return False
    
    def update_gpa(self, gpa: float) -> None:
        """Update student's GPA."""
        self._gpa = gpa
        self._updated_at = datetime.now()
    
    def add_credits(self, credits: int) -> None:
        """Add credits to student's total."""
        self._total_credits += credits
        self._updated_at = datetime.now()
    
    def get_role(self) -> str:
        """Get the role of the user."""
        return "student"
    
    def to_dict(self) -> dict:
        """Convert student to dictionary for serialization."""
        return {
            'user_id': self.user_id,
            'email': self.email,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'full_name': self.full_name,
            'date_of_birth': self.date_of_birth.isoformat(),
            'student_id': self.student_id,
            'enrollment_date': self.enrollment_date.isoformat(),
            'grade_level': self.grade_level,
            'courses': self.courses,
            'gpa': self.gpa,
            'total_credits': self.total_credits,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
        }