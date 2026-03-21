from typing import List, Optional
from datetime import datetime
from src.infrastructure.database.models.grade_model import GradeModel
from src.domain.entities.grade import Grade, GradeType
from src.domain.repositories.grade_repository import GradeRepository


class MySQLGradeRepository(GradeRepository):
    """MySQL implementation of GradeRepository."""

    def save(self, grade: Grade) -> None:
        """Save a grade to the database."""
        grade_model, created = GradeModel.objects.get_or_create(
            grade_id=grade.grade_id,
            defaults={
                'student_id': grade.student_id,
                'course_id': grade.course_id,
                'grade_type': grade.grade_type.value,
                'score': grade.score,
                'total_points': grade.total_points,
                'assignment_name': grade.assignment_name,
                'date_assigned': grade.date_assigned,
                'date_submitted': grade.date_submitted,
                'feedback': grade.feedback,
            }
        )

        if not created:
            # Update existing record
            grade_model.student_id = grade.student_id
            grade_model.course_id = grade.course_id
            grade_model.grade_type = grade.grade_type.value
            grade_model.score = grade.score
            grade_model.total_points = grade.total_points
            grade_model.assignment_name = grade.assignment_name
            grade_model.date_assigned = grade.date_assigned
            grade_model.date_submitted = grade.date_submitted
            grade_model.feedback = grade.feedback
            grade_model.save()

    def find_by_id(self, grade_id: str) -> Optional[Grade]:
        """Find a grade by its ID."""
        try:
            grade_model = GradeModel.objects.get(grade_id=grade_id)
            return self._map_to_entity(grade_model)
        except GradeModel.DoesNotExist:
            return None

    def find_by_student_and_course(self, student_id: str, course_id: str) -> List[Grade]:
        """Find all grades for a student in a specific course."""
        grade_models = GradeModel.objects.filter(
            student_id=student_id,
            course_id=course_id
        ).order_by('-date_assigned')
        return [self._map_to_entity(model) for model in grade_models]

    def find_by_student(self, student_id: str) -> List[Grade]:
        """Find all grades for a student."""
        grade_models = GradeModel.objects.filter(student_id=student_id).order_by('-date_assigned')
        return [self._map_to_entity(model) for model in grade_models]

    def find_by_course(self, course_id: str) -> List[Grade]:
        """Find all grades for a course."""
        grade_models = GradeModel.objects.filter(course_id=course_id).order_by('-date_assigned')
        return [self._map_to_entity(model) for model in grade_models]

    def find_by_type(self, student_id: str, grade_type: GradeType) -> List[Grade]:
        """Find all grades of a specific type for a student."""
        grade_models = GradeModel.objects.filter(
            student_id=student_id,
            grade_type=grade_type.value
        ).order_by('-date_assigned')
        return [self._map_to_entity(model) for model in grade_models]

    def delete(self, grade_id: str) -> bool:
        """Delete a grade by its ID."""
        try:
            grade_model = GradeModel.objects.get(grade_id=grade_id)
            grade_model.delete()
            return True
        except GradeModel.DoesNotExist:
            return False

    def update_score(self, grade_id: str, score: float, total_points: float) -> bool:
        """Update a grade's score."""
        try:
            grade_model = GradeModel.objects.get(grade_id=grade_id)
            grade_model.score = score
            grade_model.total_points = total_points
            grade_model.save()
            return True
        except GradeModel.DoesNotExist:
            return False

    def add_feedback(self, grade_id: str, feedback: str) -> bool:
        """Add feedback to a grade."""
        try:
            grade_model = GradeModel.objects.get(grade_id=grade_id)
            grade_model.feedback = feedback
            grade_model.save()
            return True
        except GradeModel.DoesNotExist:
            return False

    def get_average_grade(self, student_id: str, course_id: Optional[str] = None) -> Optional[float]:
        """Get the average grade for a student, optionally filtered by course."""
        if course_id:
            grade_models = GradeModel.objects.filter(student_id=student_id, course_id=course_id)
        else:
            grade_models = GradeModel.objects.filter(student_id=student_id)

        if not grade_models.exists():
            return None

        total_score = sum(grade.score for grade in grade_models)
        total_points = sum(grade.total_points for grade in grade_models)

        if total_points == 0:
            return 0.0

        return (total_score / total_points) * 100

    def _map_to_entity(self, grade_model: GradeModel) -> Grade:
        """Map Django model to domain entity."""
        # Convert grade type string back to enum
        grade_type = GradeType(grade_model.grade_type)

        grade = Grade(
            grade_id=grade_model.grade_id,
            student_id=grade_model.student_id,
            course_id=grade_model.course_id,
            grade_type=grade_type,
            score=float(grade_model.score),
            total_points=float(grade_model.total_points),
            assignment_name=grade_model.assignment_name,
            date_assigned=grade_model.date_assigned,
            date_submitted=grade_model.date_submitted,
            feedback=grade_model.feedback
        )

        # Set private attributes directly to preserve state
        grade._created_at = grade_model.created_at
        grade._updated_at = grade_model.updated_at

        return grade