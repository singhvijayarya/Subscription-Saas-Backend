# Subscription SaaS Backend

A production-ready backend for a Subscription-Based SaaS platform built with Django REST Framework. The project provides secure authentication, subscription plan management, user subscriptions, and dashboard APIs using JWT authentication and PostgreSQL.

---

## Features

- User Registration
- Secure JWT Authentication
- User Profile Management
- Subscription Plans (Free, Basic, Premium)
- Subscribe to a Plan
- Upgrade Subscription
- Cancel Subscription
- Current Subscription Details
- Dashboard API
- Django Admin Panel
- Swagger API Documentation

---

## Tech Stack

- Python 3
- Django
- Django REST Framework
- PostgreSQL
- JWT Authentication (SimpleJWT)
- drf-spectacular (Swagger/OpenAPI)

---

## Project Structure

```
subscription-saas-backend/

├── accounts/
├── plans/
├── subscriptions/
├── dashboard/
├── config/
├── manage.py
├── requirements.txt
├── .env.example
└── README.md
```

---

## API Endpoints

### Authentication

| Method | Endpoint |
|---------|----------|
| POST | /api/auth/register/ |
| POST | /api/token/ |
| POST | /api/token/refresh/ |
| GET | /api/auth/profile/ |
| PUT | /api/auth/profile/ |

---

### Plans

| Method | Endpoint |
|---------|----------|
| GET | /api/plans/ |

---

### Subscriptions

| Method | Endpoint |
|---------|----------|
| POST | /api/subscriptions/subscribe/ |
| GET | /api/subscriptions/current/ |
| PUT | /api/subscriptions/upgrade/ |
| PUT | /api/subscriptions/cancel/ |

---

### Dashboard

| Method | Endpoint |
|---------|----------|
| GET | /api/dashboard/ |

---

## Local Setup

### Clone Repository

```bash
git clone https://github.com/yourusername/subscription-saas-backend.git
cd subscription-saas-backend
```

### Create Virtual Environment

```bash
python -m venv .venv
```

Windows

```bash
.venv\Scripts\activate
```

Linux / macOS

```bash
source .venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

### Configure Environment

Create a `.env` file.

```
SECRET_KEY=your-secret-key

DEBUG=True

DB_NAME=subscription_saas_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

---

### Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

### Create Superuser

```bash
python manage.py createsuperuser
```

---

### Run Server

```bash
python manage.py runserver
```

---

## API Documentation

Swagger UI

```
http://127.0.0.1:8000/api/docs/
```

---

## Database

- PostgreSQL
- Custom User Model
- Plan Model
- Subscription Model

---

## Authentication

JWT Token Authentication using SimpleJWT.

Access Token

Refresh Token

Protected Endpoints

---

## Future Improvements

- Stripe Integration
- Razorpay Integration
- Email Verification
- Password Reset
- Subscription Expiry Notifications
- Payment History
- Invoice Generation

---

## License

This project is intended for educational and learning purposes.