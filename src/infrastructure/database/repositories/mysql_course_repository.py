from typing import List, Optional
from datetime import datetime
from src.infrastructure.database.models.course_model import CourseModel
from src.domain.entities.course import Course
from src.domain.repositories.course_repository import CourseRepository


class MySQLCourseRepository(CourseRepository):
    """MySQL implementation of CourseRepository."""

    def save(self, course: Course) -> None:
        """Save a course to the database."""
        course_model, created = CourseModel.objects.get_or_create(
            course_id=course.course_id,
            defaults={
                'course_code': course.course_code,
                'title': course.title,
                'description': course.description,
                'credits': course.credits,
                'instructor': course.instructor,
                'max_students': course.max_students,
                'schedule': course.schedule,
                'prerequisites': course.prerequisites,
                'enrolled_students': course.enrolled_students,
                'is_active': course.is_active,
            }
        )

        if not created:
            # Update existing record
            course_model.course_code = course.course_code
            course_model.title = course.title
            course_model.description = course.description
            course_model.credits = course.credits
            course_model.instructor = course.instructor
            course_model.max_students = course.max_students
            course_model.schedule = course.schedule
            course_model.prerequisites = course.prerequisites
            course_model.enrolled_students = course.enrolled_students
            course_model.is_active = course.is_active
            course_model.save()

    def find_by_id(self, course_id: str) -> Optional[Course]:
        """Find a course by its ID."""
        try:
            course_model = CourseModel.objects.get(course_id=course_id)
            return self._map_to_entity(course_model)
        except CourseModel.DoesNotExist:
            return None

    def find_by_code(self, course_code: str) -> Optional[Course]:
        """Find a course by its code."""
        try:
            course_model = CourseModel.objects.get(course_code=course_code)
            return self._map_to_entity(course_model)
        except CourseModel.DoesNotExist:
            return None

    def find_all(self) -> List[Course]:
        """Find all courses."""
        course_models = CourseModel.objects.filter(is_active=True)
        return [self._map_to_entity(model) for model in course_models]

    def find_by_instructor(self, instructor: str) -> List[Course]:
        """Find all courses by instructor."""
        course_models = CourseModel.objects.filter(instructor=instructor, is_active=True)
        return [self._map_to_entity(model) for model in course_models]

    def delete(self, course_id: str) -> bool:
        """Delete a course by its ID."""
        try:
            course_model = CourseModel.objects.get(course_id=course_id)
            course_model.delete()
            return True
        except CourseModel.DoesNotExist:
            return False

    def enroll_student(self, course_id: str, student_id: str) -> bool:
        """Enroll a student in a course."""
        try:
            course_model = CourseModel.objects.get(course_id=course_id)
            if student_id not in course_model.enrolled_students and course_model.available_slots > 0:
                course_model.enrolled_students.append(student_id)
                course_model.save()
                return True
            return False
        except CourseModel.DoesNotExist:
            return False

    def unenroll_student(self, course_id: str, student_id: str) -> bool:
        """Unenroll a student from a course."""
        try:
            course_model = CourseModel.objects.get(course_id=course_id)
            if student_id in course_model.enrolled_students:
                course_model.enrolled_students.remove(student_id)
                course_model.save()
                return True
            return False
        except CourseModel.DoesNotExist:
            return False

    def get_enrolled_students(self, course_id: str) -> List[str]:
        """Get all enrolled students for a course."""
        try:
            course_model = CourseModel.objects.get(course_id=course_id)
            return course_model.enrolled_students
        except CourseModel.DoesNotExist:
            return []

    def _map_to_entity(self, course_model: CourseModel) -> Course:
        """Map Django model to domain entity."""
        course = Course(
            course_id=course_model.course_id,
            course_code=course_model.course_code,
            title=course_model.title,
            description=course_model.description,
            credits=course_model.credits,
            instructor=course_model.instructor,
            max_students=course_model.max_students,
            schedule=course_model.schedule,
            is_active=course_model.is_active
        )

        # Set private attributes directly to preserve state
        course._prerequisites = course_model.prerequisites
        course._enrolled_students = course_model.enrolled_students
        course._created_at = course_model.created_at
        course._updated_at = course_model.updated_at

        return course