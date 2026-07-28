# 🍕 ZestyBites - Food Delivery REST API & Web Application

[![Django](https://img.shields.io/badge/Django-4.2-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![DRF](https://img.shields.io/badge/Django_REST_Framework-3.14-red?style=for-the-badge&logo=django&logoColor=white)](https://www.django-rest-framework.org/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](LICENSE)

A complete, production-grade **Food Delivery REST API and Web Application** built with **Django** and **Django REST Framework (DRF)**. Featuring stateless token-based authentication, model serializers with deep validation, query filtering, pagination, custom permissions, Google Maps Geocoding integration, and a responsive frontend web UI.

---

## 📋 Table of Contents

- [Features](#-features)
- [Pre-Upload Security & Environment Setup](#-pre-upload-security--environment-setup)
- [Quick Start Guide](#-quick-start-guide)
  - [Windows Automation](#-windows-automation)
  - [Manual Setup (Cross-Platform)](#-manual-setup-cross-platform)
- [Seeded User Credentials](#-seeded-user-credentials)
- [Application URLs](#-application-urls)
  - [Frontend Web Pages](#-frontend-web-pages)
  - [REST API Endpoints](#-rest-api-endpoints)
- [Authentication & API Usage](#-authentication--api-usage)
- [Project Architecture](#-project-architecture)
- [Testing](#-testing)
- [Technologies Used](#-technologies-used)

---

## ✨ Features

- **Stateless REST API**: Built with Django REST Framework adhering to pure RESTful constraints.
- **Token Authentication**: Secure Token-based authentication using DRF's `authtoken`.
- **Object-Level Permissions**: Custom permissions (`IsOwnerOrAdmin`) ensuring users only view and manage their own orders.
- **Advanced Query Filtering & Pagination**: `PageNumberPagination` (5 items/page) and `django-filter` support (`?status=pending`).
- **Google Maps Geocoding Integration**: Server-side address geocoding using Google Maps API.
- **Database Seeding**: One-command seed script to generate sample categories, menu items with INR prices, customers, courier, and superuser accounts.
- **Interactive Web Frontend**: Clean UI for exploring menu items, placing orders, tracking status, and navigating categories.

---

## 🔒 Pre-Upload Security & Environment Setup

> [!IMPORTANT]
> **Never commit your `.env` file or sensitive API keys to GitHub.**

This repository follows strict security practices:
1. `.env` is listed in `.gitignore` to prevent secret leakages.
2. An environment template file [`.env.example`](file:///.env.example) is provided as a safe baseline.

### Setting Up Environment Variables

1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```
   *On Windows (Command Prompt):*
   ```cmd
   copy .env.example .env
   ```

2. Edit `.env` to configure your environment:
   ```env
   SECRET_KEY=django-insecure-your-custom-secret-key-here
   DEBUG=True
   ALLOWED_HOSTS=127.0.0.1,localhost,*
   GOOGLE_MAPS_API_KEY=YOUR_ACTUAL_GOOGLE_MAPS_API_KEY
   ```

---

## 🚀 Quick Start Guide

### 📂 Windows Automation

If you are on Windows, you can automate virtual environment creation, dependency installation, database migration, and server startup by running:

```cmd
run_server.bat
```

---

### 🛠️ Manual Setup (Cross-Platform)

#### 1. Clone the Repository
```bash
git clone https://github.com/your-username/food-delivery-api.git
cd food-delivery-api
```

#### 2. Create & Activate Virtual Environment

**Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

#### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 4. Configure Environment Variables
Create your `.env` file from `.env.example` as described in the [Pre-Upload Security section](#-pre-upload-security--environment-setup).

#### 5. Apply Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

#### 6. Seed the Database (Recommended)
Populate the database with sample categories, localized menu items, test users, and orders:
```bash
python seed_database.py
```

#### 7. Run the Development Server
```bash
python manage.py runserver
```

---

## 🔑 Seeded User Credentials

When you run `python seed_database.py`, the following demo accounts are created:

| Role | Username | Password | Email |
|---|---|---|---|
| **Superuser (Admin)** | `admin` | `admin123` | `admin@zestybites.com` |
| **Customer** | `john_doe` | `john123` | `john@zestybites.com` |
| **Customer** | `jane_smith` | `jane123` | `jane@zestybites.com` |
| **Customer** | `customer1` | `c1` | `c1@gmail.com` |
| **Customer** | `customer2` | `c2` | `c2@gmail.com` |
| **Customer** | `customer3` | `c3` | `c3@gmail.com` |
| **Courier** | `courier` | `courier123` | `courier@zestybites.com` |

---

## 🌐 Application URLs

### 💻 Frontend Web Pages

| Page | URL | Description |
|---|---|---|
| **Home / Landing** | `http://127.0.0.1:8000/` | Public homepage with featured menu items |
| **Login** | `http://127.0.0.1:8000/login/` | User authentication interface |
| **Register** | `http://127.0.0.1:8000/register/` | Account creation interface |
| **Dashboard** | `http://127.0.0.1:8000/dashboard/` | User account overview & recent activity |
| **Categories** | `http://127.0.0.1:8000/categories/` | Explore food categories |
| **Menu Items** | `http://127.0.0.1:8000/menu-items/` | Browse menu items catalog |
| **Orders** | `http://127.0.0.1:8000/orders/` | Track and manage food orders |
| **Profile** | `http://127.0.0.1:8000/profile/` | User account settings |

---

### ⚙️ REST API Endpoints

| Resource | HTTP Method | Endpoint | Auth Required | Description |
|---|---|---|---|---|
| **Categories** | `GET` | `/api/categories/` | No | List all food categories |
| | `POST` | `/api/categories/` | Admin | Create a food category |
| | `GET` | `/api/categories/<id>/` | No | Retrieve category details |
| **Menu Items** | `GET` | `/api/menu-items/` | No | List menu items with pagination |
| | `POST` | `/api/menu-items/` | Admin | Create a menu item |
| | `GET` | `/api/menu-items/<id>/` | No | Retrieve menu item details |
| | `PUT/PATCH` | `/api/menu-items/<id>/` | Admin | Update a menu item |
| | `DELETE` | `/api/menu-items/<id>/` | Admin | Delete a menu item |
| **Orders** | `GET` | `/api/orders/` | Yes | List user's orders (supports `?status=pending`) |
| | `POST` | `/api/orders/` | Yes | Place a new order |
| | `GET` | `/api/orders/<id>/` | Yes | Retrieve order details |
| | `PUT/PATCH` | `/api/orders/<id>/` | Yes | Update order status/address |
| | `DELETE` | `/api/orders/<id>/` | Yes | Cancel order |
| **Authentication** | `POST` | `/api/register/` | No | Register new user account |
| | `POST` | `/api-token-auth/` | No | Obtain DRF Auth Token |
| **Geocoding** | `POST` | `/api/geocode/` | Yes | Convert address to lat/lng coordinates |

---

## 🔐 Authentication & API Usage

### Step 1: Obtain Auth Token

Send a `POST` request to `/api-token-auth/`:

```bash
curl -X POST http://127.0.0.1:8000/api-token-auth/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john_doe",
    "password": "john123"
  }'
```

**Response:**
```json
{
  "token": "9944b09199c62bcf9418ad846d0e4ee7071304f"
}
```

### Step 2: Use Token in Requests

Include the token in the `Authorization` header:

```bash
curl -X GET http://127.0.0.1:8000/api/orders/ \
  -H "Authorization: Token 9944b09199c62bcf9418ad846d0e4ee7071304f"
```

---

## 🏗️ Project Architecture

```
Food Delivery/
├── manage.py                  # Django management CLI
├── requirements.txt           # Python dependencies
├── .env.example               # Environment template (NO SECRETS)
├── .gitignore                 # GitHub ignore rules
├── README.md                  # Project documentation
├── seed_database.py           # Database seeder script
├── run_server.bat             # Windows runner script
│
├── food_delivery_api/         # Core Django Project Package
│   ├── settings.py            # Main project configuration
│   ├── urls.py                # Global URL router
│   └── wsgi.py                # WSGI application entrypoint
│
├── api/                       # REST API Application
│   ├── models.py              # Category, MenuItem, Order models
│   ├── serializers.py         # DRF Serializers with field validation
│   ├── views.py               # APIView, GenericAPIView, ModelViewSet
│   ├── urls.py                # API router mapping
│   ├── permissions.py         # IsOwnerOrAdmin permission class
│   ├── pagination.py          # Custom PageNumber & Cursor pagination
│   ├── filters.py             # Order & MenuItem django-filters
│   ├── utils.py               # Google Maps geocoding utility
│   └── tests.py               # API test suite
│
└── frontend/                  # Web Interface Application
    ├── urls.py                # Web page URL routing
    ├── views.py               # Web page rendering views
    └── templates/frontend/    # Responsive HTML5/CSS3 templates
```

---

## 🧪 Testing

Run the automated test suite:

```bash
python manage.py test api
```

The test suite covers:
- Category API (List, Retrieve)
- MenuItem CRUD and validation (e.g., price > 0)
- Order API (Create, List, Filter)
- Authentication enforcement (401 for unauthenticated requests)
- Object-level permissions (users only access their own orders)

---

## 🛠️ Technologies Used

- **Framework**: Django 4.2 & Django REST Framework 3.14
- **Database**: SQLite3
- **Authentication**: DRF Token Authentication
- **Filtering**: `django-filter`
- **External Integration**: Google Maps Geocoding API
- **Frontend**: HTML5, CSS3, JavaScript (Fetch API), FontAwesome

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
