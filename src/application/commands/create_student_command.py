from dataclasses import dataclass
from datetime import datetime


@dataclass
class CreateStudentCommand:
    """Command for creating a new student."""
    
    user_id: str
    email: str
    first_name: str
    last_name: str
    date_of_birth: datetime
    student_id: str
    enrollment_date: datetime
    grade_level: str