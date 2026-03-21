# Student Portal - Clean Architecture with Django and MySQL

A comprehensive student portal built using Django and MySQL following Clean Architecture principles. This project demonstrates how to implement a maintainable, testable, and scalable web application using modern software architecture patterns.

## Features

### Student Features

- **User Authentication**: Secure login and registration system
- **Student Dashboard**: Overview of academic information and recent activity
- **Profile Management**: Update personal information and contact details
- **Course Enrollment**: Browse available courses and enroll in classes
- **Grade Tracking**: View grades, assignments, and academic performance
- **Course Management**: View enrolled courses and course details

### Admin Features

- **Django Admin Interface**: Comprehensive admin panel for managing all data
- **Student Management**: Create, update, and manage student records
- **Course Administration**: Manage course catalog, schedules, and enrollment
- **Grade Management**: Enter and manage student grades
- **System Configuration**: Configure system settings and user roles

## Architecture

This project follows Clean Architecture principles with the following layers:

### 1. Domain Layer (`src/domain/`)

- **Entities**: Core business objects (Student, Course, Grade)
- **Value Objects**: Immutable domain concepts (Email)
- **Services**: Business logic and domain rules
- **Repositories**: Abstract interfaces for data access

### 2. Application Layer (`src/application/`)

- **Use Cases**: Orchestrate domain objects to accomplish business tasks
- **Commands**: Input/output DTOs for use cases
- **Services**: Coordinate multiple use cases

### 3. Infrastructure Layer (`src/infrastructure/`)

- **Database Models**: Django ORM models
- **Repositories**: Implement repository interfaces
- **Services**: External service implementations

### 4. Presentation Layer (`src/presentation/`)

- **Views**: Django views that delegate to use cases
- **Templates**: HTML templates with Bootstrap
- **Forms**: Django forms for data validation

## Technology Stack

- **Backend**: Django 4.2+
- **Database**: MySQL with mysqlclient
- **Frontend**: Bootstrap 5, Font Awesome
- **Authentication**: Django's built-in auth system

## Installation

### Prerequisites

1. **Python 3.8+**
2. **MySQL Database**
3. **Virtual Environment (recommended)**

### Setup Instructions

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd student-portal
   ```

2. **Create and activate virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Set up MySQL database**

   ```sql
   CREATE DATABASE student_portal_db;
   ```

5. **Configure database settings**
   Edit `student_portal/settings.py` and update the DATABASES configuration:

   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.mysql',
           'NAME': 'student_portal_db',
           'USER': 'your_mysql_user',
           'PASSWORD': 'your_mysql_password',
           'HOST': 'localhost',
           'PORT': '3306',
       }
   }
   ```

6. **Run migrations**

   ```bash
   python manage.py migrate
   ```

7. **Create superuser**

   ```bash
   python manage.py createsuperuser
   ```

8. **Run the development server**
   ```bash
   python manage.py runserver
   ```

## Usage

### Accessing the Application

1. **Student Portal**: Visit `http://localhost:8000/`
2. **Admin Interface**: Visit `http://localhost:8000/admin/` and log in with your superuser credentials

### Initial Setup

1. **Log in to Admin Interface**: Use the superuser credentials created during setup
2. **Create Students**: Add student records through the admin interface
3. **Create Courses**: Add courses to the system
4. **Manage Data**: Use the admin interface to manage all aspects of the system

## Project Structure

```
student_portal/
├── src/
│   ├── domain/                    # Core business logic
│   │   ├── entities/             # Domain entities
│   │   ├── value_objects/        # Value objects
│   │   ├── services/             # Domain services
│   │   └── repositories/         # Repository interfaces
│   ├── application/               # Use cases and orchestration
│   │   ├── use_cases/            # Business use cases
│   │   ├── commands/             # Command objects
│   │   └── services/             # Application services
│   ├── infrastructure/            # Technical implementations
│   │   ├── database/             # Django models and repositories
│   │   └── services/             # External services
│   └── presentation/              # Django views and templates
│       ├── views/                # Django views
│       ├── templates/            # HTML templates
│       └── forms/                # Django forms
├── student_portal/                # Django project configuration
├── manage.py                      # Django management script
├── requirements.txt               # Python dependencies
└── README.md                      # This file
```

## Development

### Adding New Features

1. **Domain Layer**: Define entities, value objects, and repository interfaces
2. **Application Layer**: Create use cases and commands
3. **Infrastructure Layer**: Implement repositories and services
4. **Presentation Layer**: Create views and templates

### Testing

The project is designed to be highly testable. Each layer can be tested independently:

```bash
# Run all tests
python manage.py test

# Run tests for a specific app
python manage.py test src.domain
```

### Code Style

The project follows Django and Python best practices:

- PEP 8 compliance
- Type hints where appropriate
- Comprehensive docstrings
- Clean separation of concerns

## Security

- Password hashing with Django's built-in security
- CSRF protection enabled
- SQL injection prevention through Django ORM
- XSS protection with template escaping
- Role-based access control

## Deployment

### Production Considerations

1. **Environment Variables**: Use environment variables for sensitive configuration
2. **Static Files**: Configure static file serving for production
3. **Database**: Use a production-ready MySQL setup
4. **Security**: Set `DEBUG = False` and configure allowed hosts
5. **SSL/TLS**: Enable HTTPS in production

### Docker (Optional)

A Docker configuration can be added for containerized deployment:

```dockerfile
FROM python:3.10
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes following Clean Architecture principles
4. Write tests for your changes
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Support

For questions, issues, or feature requests, please:

- Create an issue in the repository
- Check the Django documentation for framework-related questions
- Review the Clean Architecture documentation for architectural guidance

## Acknowledgments

- Django Framework for the web framework
- MySQL for the database
- Bootstrap for the frontend styling
- Font Awesome for icons
