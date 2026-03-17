import unittest
from datetime import date
from src.domain.entities.student import Student


class TestStudentEntity(unittest.TestCase):
    """Test cases for the Student entity."""
    
    def setUp(self):
        """Set up test data."""
        self.student_data = {
            'user_id': 'user_001',
            'email': 'test@example.com',
            'first_name': 'John',
            'last_name': 'Doe',
            'date_of_birth': date(2003, 5, 15),
            'student_id': 'STD001',
            'enrollment_date': date(2023, 9, 1),
            'grade_level': '10th Grade',
            'is_active': True
        }
    
    def test_student_creation(self):
        """Test that a student can be created with valid data."""
        student = Student(**self.student_data)
        
        self.assertEqual(student.user_id, 'user_001')
        self.assertEqual(student.email, 'test@example.com')
        self.assertEqual(student.first_name, 'John')
        self.assertEqual(student.last_name, 'Doe')
        self.assertEqual(student.full_name, 'John Doe')
        self.assertEqual(student.student_id, 'STD001')
        self.assertEqual(student.grade_level, '10th Grade')
        self.assertTrue(student.is_active)
    
    def test_student_enrollment_in_course(self):
        """Test that a student can be enrolled in a course."""
        student = Student(**self.student_data)
        
        # Initially no courses
        self.assertEqual(len(student.courses), 0)
        
        # Enroll in a course
        student.enroll_in_course('CSE101')
        self.assertIn('CSE101', student.courses)
        self.assertEqual(len(student.courses), 1)
        
        # Enrolling again should not duplicate
        student.enroll_in_course('CSE101')
        self.assertEqual(len(student.courses), 1)
    
    def test_student_drop_course(self):
        """Test that a student can drop a course."""
        student = Student(**self.student_data)
        student.enroll_in_course('CSE101')
        
        # Drop the course
        result = student.drop_course('CSE101')
        self.assertTrue(result)
        self.assertNotIn('CSE101', student.courses)
        
        # Dropping a non-existent course should return False
        result = student.drop_course('CSE102')
        self.assertFalse(result)
    
    def test_student_update_gpa(self):
        """Test that a student's GPA can be updated."""
        student = Student(**self.student_data)
        
        # Initially no GPA
        self.assertIsNone(student.gpa)
        
        # Update GPA
        student.update_gpa(3.7)
        self.assertEqual(student.gpa, 3.7)
    
    def test_student_add_credits(self):
        """Test that credits can be added to a student."""
        student = Student(**self.student_data)
        
        # Initially no credits
        self.assertEqual(student.total_credits, 0)
        
        # Add credits
        student.add_credits(3)
        self.assertEqual(student.total_credits, 3)
        
        # Add more credits
        student.add_credits(4)
        self.assertEqual(student.total_credits, 7)
    
    def test_student_deactivate(self):
        """Test that a student can be deactivated."""
        student = Student(**self.student_data)
        self.assertTrue(student.is_active)
        
        student.deactivate()
        self.assertFalse(student.is_active)
    
    def test_student_activate(self):
        """Test that a student can be activated."""
        student = Student(**self.student_data)
        student.deactivate()
        self.assertFalse(student.is_active)
        
        student.activate()
        self.assertTrue(student.is_active)
    
    def test_student_to_dict(self):
        """Test that a student can be converted to a dictionary."""
        student = Student(**self.student_data)
        student.enroll_in_course('CSE101')
        student.update_gpa(3.7)
        student.add_credits(12)
        
        student_dict = student.to_dict()
        
        self.assertEqual(student_dict['user_id'], 'user_001')
        self.assertEqual(student_dict['email'], 'test@example.com')
        self.assertEqual(student_dict['full_name'], 'John Doe')
        self.assertEqual(student_dict['student_id'], 'STD001')
        self.assertEqual(student_dict['grade_level'], '10th Grade')
        self.assertEqual(student_dict['courses'], ['CSE101'])
        self.assertEqual(student_dict['gpa'], 3.7)
        self.assertEqual(student_dict['total_credits'], 12)
        self.assertTrue(student_dict['is_active'])


if __name__ == '__main__':
    unittest.main()