# UniverCRM - University Management System

A Django-based web application for managing university data including faculties, departments (kafedras), subjects, teachers, groups, and students.

## Features

- **Dashboard**: Overview statistics with charts showing counts of all entities
- **Faculty Management**: Create, edit, delete, and view faculties
- **Kafedra (Department) Management**: Manage university departments
- **Subject Management**: Track and manage subjects
- **Teacher Management**: Manage teacher information
- **Group Management**: Organize student groups
- **Student Management**: Track student records
- **Authentication**: Login/logout system with user authentication

## Tech Stack

- **Backend**: Django (Python)
- **Database**: SQLite
- **Frontend**: HTML, CSS, JavaScript
- **Charts**: Chart.js for data visualization

## Project Structure

```
UniverCRM/
├── admin_app/              # Main application
│   ├── models.py          # Database models
│   ├── views.py           # View functions
│   ├── forms.py           # Django forms
│   ├── services.py        # Database services
│   └── urls.py            # URL routing
├── config/                # Django configuration
├── templates/             # HTML templates
│   ├── index.html        # Dashboard
│   ├── sidebar.html      # Navigation sidebar
│   └── [entity]/         # Entity-specific templates
├── static/               # Static files (CSS, JS, images)
└── manage.py            # Django management script
```

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd UniverCRM
   ```

2. **Create virtual environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # On Windows
   source .venv/bin/activate  # On Linux/Mac
   ```

3. **Install dependencies**
   ```bash
   pip install django
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   Open your browser and navigate to `http://127.0.0.1:8000`

## Usage

1. **Login**: Use your credentials to access the system
2. **Dashboard**: View statistics and charts
3. **Manage Entities**: Use the sidebar to navigate to different sections
4. **CRUD Operations**: Create, read, update, and delete records for each entity

## Database Models

- **Faculty**: University faculties
- **Kofedra**: Departments within faculties
- **Subject**: Academic subjects
- **Teacher**: Teacher information
- **Group**: Student groups
- **Student**: Student records

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available for educational purposes.

## Author

Developed as a university management system.
