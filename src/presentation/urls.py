from django.urls import path
from .views import auth_views, student_views

app_name = 'student_portal'

urlpatterns = [
    # Authentication URLs
    path('', auth_views.login_view, name='login'),
    path('logout/', auth_views.logout_view, name='logout'),
    path('register/', auth_views.register_view, name='register'),

    # Student Dashboard
    path('dashboard/', student_views.dashboard, name='dashboard'),

    # Profile Management
    path('profile/', student_views.profile_view, name='profile'),
    path('profile/update/', student_views.update_profile, name='update_profile'),

    # Course Management
    path('courses/', student_views.courses_view, name='courses'),
    path('courses/enroll/<str:course_id>/', student_views.enroll_course, name='enroll_course'),
    path('courses/drop/<str:course_id>/', student_views.drop_course, name='drop_course'),
    path('courses/<str:course_id>/', student_views.course_detail, name='course_detail'),

    # Grade Management
    path('grades/', student_views.grades_view, name='grades'),
]