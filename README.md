# 🌱 Freshteh — Charity Management System

Freshteh is a web-based charity management system developed using Python and Django. It provides a platform for managing users, volunteer applications, administrative operations, and organizational activities.

The project focuses on role-based access control, user management, and asynchronous background task processing.

---

## ✨ Key Features

- **Custom User Model:** Uses a customized Django user model.
- **Phone Number Authentication:** User authentication based on phone numbers.
- **OTP Verification:** One-time password verification for registration and password recovery.
- **Asynchronous Tasks:** Background task processing using Celery and Redis.
- **Automatic Profile Creation:** Creates user profiles automatically using Django signals.
- **Profile Management:** Allows users to manage their personal information.
- **Password Management:** Supports password changes and recovery.
- **Role-Based Access Control (RBAC):** Provides different access levels for:
  - Normal Users
  - Leaders
  - Administrators
- **Volunteer Application Management:** Handles cooperation and volunteer applications.
- **Interview Management:** Supports reviewing applications and managing interview feedback.
- **Dashboard Management:** Provides separate dashboards based on user roles.

---

## 🛠️ Tech Stack

| Technology | Version | Purpose |
|---|---|---|
| Python | — | Programming Language |
| Django | 5.2 | Backend Framework |
| SQLite | — | Relational Database |
| Redis | — | Cache and Message Broker |
| django-redis | 7.0.0 | Django Cache Backend |
| redis | 8.0.1 | Python Redis Client |
| Celery | 5.6.3 | Asynchronous Task Processing |
| python-decouple | 3.8 | Environment Configuration |
| HTML5 | — | Frontend Structure |
| CSS3 | — | Styling |
| Font Awesome | — | Icons |
| Toastify.js | — | Notifications |

---

## 🏗️ Project Architecture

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
│
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## 🗄️ Database

The project uses **SQLite** as its database engine for development and data storage.

---

## 📸 Screenshots

Screenshots of the Freshteh application interface will be added soon.

### 🏠 Home Page

### 🔐 Admin Dashboard

### 👥 Leader Dashboard

### 👤 User Dashboard

---

## 🚀 Getting Started

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Fatemeyari/django-freshteh.git
```

```bash
cd django-freshteh
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment:

**Linux / macOS:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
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
```

Make sure the environment variable names match those used in your Django settings.

**Important:** Never commit your actual `.env` file or expose secret credentials.

### 5. Apply Database Migrations

```bash
python manage.py migrate
```

### 6. Run the Development Server

```bash
python manage.py runserver
```

Open the application in your browser:

```text
http://127.0.0.1:8000/
```

---

## ⚙️ Development Environment

The application uses the following components during development:

| Component | Purpose |
|---|---|
| Django | Handles HTTP requests and application logic |
| SQLite | Stores application data |
| Redis | Provides caching and message broker services |
| Celery Worker | Executes asynchronous background tasks |

Redis is used as the cache backend for Django and as the message broker and result backend for Celery.

Make sure the Redis server is running before starting the application.

To start a Celery worker:

```bash
celery -A freshteh worker --loglevel=info
```

---

## 🔒 Security Notes

- Environment variables are used to manage sensitive configuration.
- Django's built-in password validation system is enabled.
- CSRF protection is enabled through Django middleware.
- Role-based access control is used to manage user permissions.

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

If you find an issue or have an idea for improvement, feel free to open an issue or submit a pull request.

---

## 📄 License

This project is developed for educational and portfolio purposes.

---

## 👩‍💻 Author

**Fateme Yari**

GitHub: [@Fatemeyari](https://github.com/Fatemeyari)
