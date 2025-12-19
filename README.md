# User Registration System (Django)

This project is a Django-based User Registration System built to understand and practice Django fundamentals such as models, views, forms, templates, and the Django admin panel.

## Features

- User registration functionality
- Django admin backend
- Database-driven user management
- Clean and beginner-friendly project structure

## Tech Stack

- Python 3.x
- Django
- SQLite (default database)
- HTML, CSS

## Project Structure

user_registration/
├── manage.py
├── user_registration/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── app_name/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── admin.py
│   └── urls.py
├── templates/
├── static/
└── .gitignore

## Installation and Setup

1. Clone the repository
git clone https://github.com/YOUR_USERNAME/user_registration.git
cd user_registration

2. Create a virtual environment
python -m venv venv

3. Activate the virtual environment
Windows:
venv\Scripts\activate
Mac/Linux:
source venv/bin/activate

4. Install dependencies
pip install django

5. Run migrations
python manage.py makemigrations
python manage.py migrate

6. Create a superuser
python manage.py createsuperuser

7. Run the development server
python manage.py runserver

Open in browser:
http://127.0.0.1:8000/
Admin panel:
http://127.0.0.1:8000/admin/

## Environment Variables

Do not commit sensitive information such as SECRET_KEY or database credentials. Use a .env file for environment variables.

## Notes

- db.sqlite3 is ignored using .gitignore
- Virtual environment is not committed
- This project is intended for learning and practice

## License

This project is open-source and available for educational purposes.

## Author

Debopoma Mukherjee
GitHub: https://github.com/Debopoma-Mukherjee
