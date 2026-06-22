# 🚀 Advanced Django Blog Management System

<div align="center">

![Django](https://img.shields.io/badge/Django-5.2-green?style=for-the-badge\&logo=django)
![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge\&logo=python)
![SQLite](https://img.shields.io/badge/SQLite-Database-blue?style=for-the-badge\&logo=sqlite)
![Bootstrap](https://img.shields.io/badge/Bootstrap-Frontend-purple?style=for-the-badge\&logo=bootstrap)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

### A Full-Featured Blogging Platform Built with Django

A modern and scalable blog management system that enables users to create, publish, manage, search, and interact with blog posts through an intuitive interface while demonstrating Django best practices and industry-standard architecture.

</div>

---

# 📖 Project Overview

The **Advanced Django Blog Management System** is a dynamic web application developed using **Python** and **Django**. The project provides a complete blogging solution where authenticated users can create and manage blogs while visitors can browse, search, and read published content.

This project demonstrates the practical implementation of Django's core concepts including authentication, authorization, ORM relationships, CRUD operations, file uploads, search functionality, custom context processors, slug generation, admin customization, and template inheritance.

It serves as an excellent portfolio project showcasing backend development skills using Django.

---

# 🎯 Project Objectives

* Develop a secure blogging platform.
* Implement complete CRUD operations.
* Practice Django ORM relationships.
* Learn authentication and authorization.
* Implement image uploading.
* Provide category-based filtering.
* Implement search functionality.
* Manage blogs through Django Admin.
* Build reusable templates.
* Follow MVC/MVT architecture.

---

# ✨ Key Features

## 🔐 User Authentication

The application provides a secure authentication system powered by **Django Authentication** and **Django Allauth**, allowing users to access the platform using either traditional credentials or their Google account.

### Features

* User Registration
* Secure User Login
* Google Social Login (OAuth 2.0)
* Logout
* Session-Based Authentication
* Password Encryption
* Protected Views using `@login_required`
* Automatic User Creation via Google Authentication
* Password Reset Support
* Account Management
* Authentication Middleware
* Secure Session Handling
  

### Google OAuth Integration

This project integrates **Google OAuth 2.0** using **Django Allauth**, enabling users to authenticate quickly and securely without creating a separate account.

Benefits include:

* One-click Sign In with Google
* Secure OAuth 2.0 Authentication
* Automatic Account Registration
* Email Verification from Google
* Reduced Password Management
* Improved User Experience

The authentication flow is implemented using:

* Django Authentication System
* Django Allauth
* Google OAuth 2.0
* Session Authentication


---

## ✍ Blog Management

* Create Blog
* Publish Blog
* Draft Blog
* Featured Blog
* Blog Editing via Admin
* Blog Deletion
* Automatic Slug Generation
* Author-Based Blog Management

---

## 🏷 Category Management

* Multiple Categories
* Dynamic Category Navigation
* Category Filtering
* Reusable Context Processor

---

## 📰 Blog Display

* Featured Blogs
* Latest Blogs
* Blog Detail Page
* SEO-Friendly URLs
* Rich Content Display

---

## 💬 Comment System

* Authenticated Users Can Comment
* Blog-wise Comments
* Comment Count
* Database Relationships

---

## 🔍 Search Functionality

Users can search blogs using:

* Blog Title
* Blog Description
* Blog Content

Implemented using Django ORM **Q Objects**.

---

## 🖼 Media Upload

* Upload Blog Images
* Image Preview
* Organized Media Folder
* Pillow Integration

---

## ⚙ Django Admin

Customized Admin Dashboard featuring:

* Blog Search
* Featured Toggle
* Category Management
* Auto Slug Generation
* List Display
* Filters
* Search Fields

---

# 🏗 System Modules

### Home Module

* Featured Blogs
* Latest Blogs
* Categories
* Dynamic Content

---

### Authentication Module

* Registration
* Login
* Logout
* User Sessions

---

### Blog Module

* Create Blog
* View Blog
* Blog Details
* Image Upload

---

### Category Module

* Category Listing
* Category Filtering

---

### Comment Module

* Add Comment
* Display Comments
* Comment Counter

---

### Search Module

* Keyword Search
* Full Blog Search

---

### Admin Module

* Blog Management
* Category Management
* User Management
* Comment Management

---

# 🏛 Database Design

## Category

| Field         | Type      |
| ------------- | --------- |
| Category Name | CharField |
| Created At    | DateTime  |
| Updated At    | DateTime  |

---

## Blog

| Field             | Type              |
| ----------------- | ----------------- |
| Title             | CharField         |
| Slug              | SlugField         |
| Category          | ForeignKey        |
| Author            | ForeignKey        |
| Status            | Draft / Published |
| Featured          | Boolean           |
| Image             | ImageField        |
| Short Description | TextField         |
| Blog Body         | TextField         |
| Created At        | DateTime          |
| Updated At        | DateTime          |

---

## Comment

| Field      | Type       |
| ---------- | ---------- |
| User       | ForeignKey |
| Blog       | ForeignKey |
| Comment    | TextField  |
| Created At | DateTime   |

---

# 🛠 Technologies Used

## Backend

* Python
* Django
* Django ORM
* Django Authentication
* Django Admin
* Django Forms

## Frontend

* HTML5
* CSS3
* Bootstrap
* JavaScript

## Database

* SQLite

## Libraries & Packages

- Django Allauth
- Google OAuth 2.0
- Pillow
- Crispy Forms
- Crispy Bootstrap4

---

# 📚 Django Concepts Demonstrated

* Django Models
* Django Views
* URL Routing
* Template Inheritance
* Template Tags
* Context Processors
* Forms
* Model Forms
* Authentication
* Authorization
* Sessions
* Middleware
* Slug Generation
* Image Upload
* File Handling
* Static Files
* Media Files
* CRUD Operations
* ORM Queries
* Foreign Keys
* Q Objects
* Admin Customization
* Decorators
* MVT Architecture

---

# 📂 Project Structure

```
blog_website/
│
├── blog_app/
│   ├── admin.py
│   ├── apps.py
│   ├── context_processors.py
│   ├── forms.py
│   ├── migrations/
│   ├── models.py
│   ├── static/
│   ├── templates/
│   ├── urls.py
│   └── views.py
│
├── blog_website/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── media/
├── requirements.txt
├── manage.py
└── README.md
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/MH_Blogs.git
```

Move into the project

```bash
cd MH_Blogs
```

Create virtual environment

```bash
python -m venv env
```

Activate environment

### Windows

```bash
env\Scripts\activate
```

### Linux / macOS

```bash
source env/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run migrations

```bash
python manage.py migrate
```

Create superuser

```bash
python manage.py createsuperuser
```

Run server

```bash
python manage.py runserver
```

Open

```
http://127.0.0.1:8000/
```

---

# 📈 Learning Outcomes

This project demonstrates practical knowledge of:

* Backend Development
* Django Framework
* Database Design
* Authentication Systems
* CRUD Applications
* MVC/MVT Architecture
* File Upload Handling
* Query Optimization
* Search Implementation
* Clean Project Structure
* Admin Panel Customization

---

# 🔒 Security Features

The application follows Django's recommended security practices to ensure user data and authentication remain secure.

### Implemented Security Measures

* Password Hashing
* CSRF Protection
* Session Authentication
* Login Required Decorators
* Google OAuth 2.0 Authentication
* Protected Routes
* Secure User Authentication
* Form Validation
* ORM-Based Database Queries (Prevents SQL Injection)
* XSS Protection using Django Templates
* Automatic Slug Generation
* Authentication Middleware
* Secure Media Upload Handling

  ---

# 🔮 Future Enhancements

* Rich Text Editor (CKEditor)
* REST API
* JWT Authentication
* User Profiles
* Blog Likes
* Blog Bookmarks
* Tags
* Pagination
* Email Verification
* Social Login
* Dashboard Analytics
* Dark Mode
* Responsive Improvements
* Notifications
* Related Posts
* Reading Time
* View Counter

---

# 👨‍💻 Author

**Muhammad Haseeb**

Python & Django Developer

* GitHub: https://github.com/MuhammadHaseeb3112

---

# ⭐ If you found this project useful

Please consider giving this repository a **Star ⭐**.
