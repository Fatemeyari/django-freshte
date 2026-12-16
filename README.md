# 🕊️ Freshteh — Charity Management System

**Freshteh** is a charity management platform built with **Python and Django**. It provides a centralized environment for managing users, volunteer applications, evaluation processes, and organizational activities.

The project follows a role-based architecture and provides separate dashboards for administrators, leaders, and regular users.

Freshteh aims to simplify administrative workflows and improve the management of charitable activities through a structured web-based system.

---

## ✨ Key Features

### 🔐 Authentication & User Management

- Custom User Model based on Django authentication.
- Phone number-based user authentication.
- OTP verification for user registration and password recovery.
- Asynchronous SMS processing using Celery.
- Automated profile creation using Django signals.
- User profile management and password updates.

### 👥 Role-Based Access Control (RBAC)

The application provides different dashboards and permissions based on user roles.

**Normal User**

- Access to personal dashboard.
- Update profile information.
- Change account password.
- View application evaluation results.

**Leader**

- View and search registered users.
- Access user profiles.
- Review applications.
- Submit and manage evaluation feedback.
- Register and manage activity reports.

**Admin**

- Manage users and their roles.
- Access administrative dashboards.
- Review user information.
- Manage evaluation records and operational reports.

### 📋 Application & Evaluation Management

- Structured volunteer application forms.
- Collection of personal and professional information.
- Recording areas of interest and availability.
- Application review and evaluation.
- Recording evaluation results and notes.
- Displaying evaluation results in user dashboards.

### 📊 Activity Reporting

- Record activity and teaching reports.
- Track course names and grade levels.
- Register activity locations and dates.
- Record start and end times.
- Maintain historical reports.

---

## 🛠️ Tech Stack

| Technology | Version | Purpose |
|---|---|---|
| Python | — | Programming Language |
| Django | 5.2 | Backend Framework |
| django-redis | 7.0.0 | Django Redis Cache Backend |
| Redis (Python Client) | 8.0.1 | Redis Communication |
| Celery | 5.6.3 | Asynchronous Task Processing |
| python-decouple | 3.8 | Environment Configuration |
| SQLite | — | Development Database |
| HTML5 | — | Frontend Structure |
| CSS3 | — | Styling |
| JavaScript | — | Frontend Interactions |
| Font Awesome | — | Icons |
| Toastify.js | — | Notifications |
| Kavenegar API | — | SMS Gateway |

---

## 🏗️ Project Architecture

The project follows a modular Django architecture.

```text
django-freshteh/
│
├── freshteh/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   ├── wsgi.py
│   └── celery.py
│
├── accounts/
│   ├── models.py
│   ├── views.py
│   ├── tasks.py
│   ├── signals.py
│   └── ...
│
├── dashboard/
│   ├── admin/
│   ├── leader/
│   ├── normal_user/
│   └── ...
│
├── forms/
│   ├── models.py
│   ├── views.py
│   └── ...
│
├── website/
│   ├── views.py
│   └── ...
│
├── templates/
├── static/

├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---


## 🚀 Getting Started

Follow these steps to run Freshteh locally.

### Prerequisites

Make sure the following tools are installed:

- Python (compatible with the project dependencies).
- pip
- Git
- Redis Server

### 1. Clone the Repository

```bash
git clone https://github.com/Fatemeyari/django-freshteh.git

cd django-freshteh
```

### 2. Create a Virtual Environment

**Linux / macOS:**

```bash
python3 -m venv venv

source venv/bin/activate
```

**Windows:**

```bash
python -m venv venv

venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install --upgrade pip

pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

You can use `.env.example` as a reference.

Example:

```ini
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=127.0.0.1,localhost

KAVENEGAR_API_KEY=your-kavenegar-api-key

CELERY_BROKER_URL=redis://127.0.0.1:6379/0
CELERY_RESULT_BACKEND=redis://127.0.0.1:6379/1
```

Make sure your environment variable names match those used in your Django settings and Celery configuration.

**Important:** Never commit your actual `.env` file or expose API keys and secret credentials.

### 5. Start Redis

Redis must be running before starting Celery.

On Linux systems:

```bash
sudo systemctl start redis-server
```

To check Redis status:

```bash
sudo systemctl status redis-server
```

To test the Redis connection:

```bash
redis-cli ping
```

Expected output:

```text
PONG
```

### 6. Apply Database Migrations

```bash
python manage.py migrate
```

### 7. Create a Superuser

```bash
python manage.py createsuperuser
```

### 8. Run the Django Development Server

```bash
python manage.py runserver
```

Open the following address in your browser:

```text
http://127.0.0.1:8000/
```

### 9. Start the Celery Worker

Open another terminal, activate the virtual environment, and run:

```bash
celery -A freshteh worker -l info
```

On Windows, depending on the execution environment, you may need:

```bash
celery -A freshteh worker -l info -P solo
```

---

## ⚙️ Development Environment

The application uses the following components during development:

| Component | Purpose |
|---|---|
| Django | Handles HTTP requests and application logic |
| Redis | Provides Redis-based services |
| Celery Worker | Executes asynchronous background tasks |
| SQLite | Stores application data |

Each service runs independently and should be started in its own terminal or managed through an appropriate process manager.

---

## 🔒 Security Notes

- Keep secret keys and API credentials in environment variables.
- Never commit `.env` files.
- Use `DEBUG=False` in production.
- Configure `ALLOWED_HOSTS` appropriately.
- Use HTTPS in production.
- Enforce appropriate authentication and authorization checks.
- Avoid exposing personal information in screenshots or logs.

---

## 🤝 Contributing

Contributions and improvements are welcome.

If you would like to contribute:

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Commit your changes.
5. Open a Pull Request.

Suggestions, bug reports, and feature requests are welcome.

---

## 📄 License

This project is intended to be released under the **MIT License**.

You are free to use, modify, distribute, and adapt this software for personal or commercial projects, subject to the terms of the license.

See the LICENSE file for details.

---

## 👨‍💻 Author

Developed by [Fateme Yari](https://github.com/Fatemeyari).

An independent Django project focused on modular architecture, role-based access control, and asynchronous task processing.
