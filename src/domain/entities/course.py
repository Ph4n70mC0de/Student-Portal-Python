from typing import List, Optional
from datetime import datetime


class Course:
    """Course entity representing an academic course."""
    
    def __init__(
        self,
        course_id: str,
        course_code: str,
        title: str,
        description: str,
        credits: int,
        instructor: str,
        max_students: int,
        schedule: str,
        is_active: bool = True
    ):
        self._course_id = course_id
        self._course_code = course_code
        self._title = title
        self._description = description
        self._credits = credits
        self._instructor = instructor
        self._max_students = max_students
        self._schedule = schedule
        self._is_active = is_active
        self._created_at = datetime.now()
        self._updated_at = datetime.now()
        self._prerequisites: List[str] = []  # List of course IDs
        self._enrolled_students: List[str] = []  # List of student IDs
    
    @property
    def course_id(self) -> str:
        return self._course_id
    
    @property
    def course_code(self) -> str:
        return self._course_code
    
    @property
    def title(self) -> str:
        return self._title
    
    @property
    def description(self) -> str:
        return self._description
    
    @property
    def credits(self) -> int:
        return self._credits
    
    @property
    def instructor(self) -> str:
        return self._instructor
    
    @property
    def max_students(self) -> int:
        return self._max_students
    
    @property
    def schedule(self) -> str:
        return self._schedule
    
    @property
    def is_active(self) -> bool:
        return self._is_active
    
    @property
    def created_at(self) -> datetime:
        return self._created_at
    
    @property
    def updated_at(self) -> datetime:
        return self._updated_at
    
    @property
    def prerequisites(self) -> List[str]:
        return self._prerequisites.copy()
    
    @property
    def enrolled_students(self) -> List[str]:
        return self._enrolled_students.copy()
    
    @property
    def current_enrollment(self) -> int:
        return len(self._enrolled_students)
    
    @property
    def available_slots(self) -> int:
        return self._max_students - len(self._enrolled_students)
    
    def add_prerequisite(self, course_id: str) -> None:
        """Add a prerequisite course."""
        if course_id not in self._prerequisites:
            self._prerequisites.append(course_id)
            self._updated_at = datetime.now()
    
    def remove_prerequisite(self, course_id: str) -> bool:
        """Remove a prerequisite course."""
        if course_id in self._prerequisites:
            self._prerequisites.remove(course_id)
            self._updated_at = datetime.now()
            return True
        return False
    
    def enroll_student(self, student_id: str) -> bool:
        """Enroll a student in the course."""
        if student_id not in self._enrolled_students and self.available_slots > 0:
            self._enrolled_students.append(student_id)
            self._updated_at = datetime.now()
            return True
        return False
    
    def unenroll_student(self, student_id: str) -> bool:
        """Unenroll a student from the course."""
        if student_id in self._enrolled_students:
            self._enrolled_students.remove(student_id)
            self._updated_at = datetime.now()
            return True
        return False
    
    def deactivate(self) -> None:
        """Deactivate the course."""
        self._is_active = False
        self._updated_at = datetime.now()
    
    def activate(self) -> None:
        """Activate the course."""
        self._is_active = True
        self._updated_at = datetime.now()
    
    def update_info(
        self,
        title: Optional[str] = None,
        description: Optional[str] = None,
        credits: Optional[int] = None,
        instructor: Optional[str] = None,
        max_students: Optional[int] = None,
        schedule: Optional[str] = None
    ) -> None:
        """Update course information."""
        if title is not None:
            self._title = title
        if description is not None:
            self._description = description
        if credits is not None:
            self._credits = credits
        if instructor is not None:
            self._instructor = instructor
        if max_students is not None:
            self._max_students = max_students
        if schedule is not None:
            self._schedule = schedule
        
        self._updated_at = datetime.now()
    
    def to_dict(self) -> dict:
        """Convert course to dictionary for serialization."""
        return {
            'course_id': self.course_id,
            'course_code': self.course_code,
            'title': self.title,
            'description': self.description,
            'credits': self.credits,
            'instructor': self.instructor,
            'max_students': self.max_students,
            'schedule': self.schedule,
            'is_active': self.is_active,
            'prerequisites': self.prerequisites,
            'enrolled_students': self.enrolled_students,
            'current_enrollment': self.current_enrollment,
            'available_slots': self.available_slots,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
        }