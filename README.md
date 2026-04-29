# ✅ TaskManager - Secure Task Management Web Application

## 📖 Introduction
TaskManager is a secure task management web application developed as the final project for the **Web Application Security** module at **ISLAIB** (Higher Institute of Applied Languages and Computer Science of Béja).

The main objective was not just to build a functional application, but to **design and integrate essential security measures from the very beginning**. The application allows authenticated users to manage their personal tasks while being protected against common web vulnerabilities (OWASP Top 10).

## 🛠️ Technologies Used

| Category | Technology | Version |
|----------|-------------|---------|
| **Backend** | Django | 4.2.7 |
| **Frontend** | HTML5, CSS3, JavaScript | - |
| **CSS Framework** | Bootstrap 5 | 5.3.0 |
| **Database** | SQLite | 3 |
| **Icons** | Font Awesome | 6.4.0 |
| **Language** | Python | 3.13 |
| **Server** | Django Development Server | - |

## ✨ Features

### 👤 Authenticated Users
- ✅ User registration with data validation
- ✅ Secure login with rate limiting (5 attempts max)
- ✅ Complete task management (CRUD operations)
- ✅ Mark tasks as completed / pending
- ✅ Dashboard with statistics (pending/completed counts)
- ✅ Profile modification

### 👑 Administrator
- ✅ User management (activate, deactivate, delete accounts)
- ✅ View all tasks across the system
- ✅ Custom Django admin panel
- ✅ Security logs consultation

## 🔒 Security Measures Implemented

| Requirement | Implementation | Status |
|-------------|----------------|--------|
| Password Hashing | PBKDF2 with 260,000 iterations | ✅ |
| SQL Injection Protection | Django ORM (prepared statements) | ✅ |
| Input Validation | Django Forms with `clean_*` methods | ✅ |
| XSS Protection | Automatic template escaping | ✅ |
| Secure Session Management | 30min expiration, HttpOnly cookies, session cycling | ✅ |
| Access Control | `@login_required`, `@user_passes_test` decorators | ✅ |
| CSRF Protection | CSRF tokens on all POST forms | ✅ |
| Logging | security.log file with IP tracking | ✅ |
| Error Handling | Generic user messages + detailed server logs | ✅ |
| Brute Force Protection | 5 attempts then 5min block | ✅ |

## 🛡️ OWASP Top 10 Compliance

| Risk | Protection |
|------|------------|
| Broken Access Control | Role-based decorators + user filtering |
| Cryptographic Failures | PBKDF2 + HttpOnly cookies |
| Injection | Django ORM (prepared statements) |
| Insecure Design | MTV architecture (Django) |
| Security Misconfiguration | Security headers enabled |
| Vulnerable Components | Django 4.2.7 (latest stable) |
| Authentication Failures | Rate limiting + generic error messages |
| Integrity Failures | Server-side form validation |
| Logging Failures | Complete audit trail in security.log |

## ⚙️ Development Process

### 1. Requirements Analysis
- Defined actors (Visitor, User, Administrator)
- Listed required features (CRUD tasks, auth, admin panel)
- Identified 9 mandatory security requirements

### 2. Technical Design
- Chose Django for built-in security features
- Designed database schema (CustomUser, Task models)
- Planned application architecture (accounts, tasks, logss apps)

### 3. Core Development
- Implemented user authentication (register, login, logout)
- Built task CRUD operations with ownership enforcement
- Created admin interface for user/task management
- Developed responsive templates with Bootstrap 5

### 4. Security Integration
- Configured PBKDF2 password hashing
- Implemented rate limiting with Django cache
- Added CSRF tokens to all forms
- Set up logging infrastructure (file-based)
- Applied access control decorators

### 5. Testing
- Tested brute force protection (5 attempts block)
- Validated SQL injection prevention (ORM)
- Verified XSS protection (auto-escaping)
- Checked data isolation between users
- Confirmed session expiration (30 min)

## 📚 What I Learned
- Deep understanding of web application security (OWASP Top 10)
- How Django's security features work internally (PBKDF2, CSRF, XSS protection)
- Importance of server-side validation vs client-side only
- Role-based access control implementation
- Secure session management best practices
- Building production-ready web applications
- Debugging template and caching issues
- Logging and audit trail importance

## 🔮 Possible Improvements
- ✅ Migration from SQLite to PostgreSQL for production
- ✅ HTTPS implementation with SSL/TLS certificate
- ✅ Two-factor authentication (2FA) with TOTP
- ✅ Password reset functionality via email
- ✅ REST API with Django REST Framework
- ✅ Automated unit tests with pytest
- ✅ Real-time log analysis dashboard for admin
- ✅ Export tasks as CSV/PDF
- ✅ Email notifications for upcoming tasks

## Access URLs

| URL | Description |
|-----|-------------|
| http://127.0.0.1:8000/ | Home page |
| /accounts/register/ | Registration |
| /accounts/login/ | Login |
| /tasks/dashboard/ | User dashboard |
| /accounts/profile/ | Profile page |
| /accounts/admin/users/ | Admin - User management |
| /tasks/admin/tasks/ | Admin - All tasks |
| /admin/ | Django admin panel |

## Test Accounts

| Role | Email | Password |
|------|-------|----------|
| Administrator | admin@gmail.com | admin0123 |


## 👤 Author

**Malek Khadhraoui**  
Cyber Security Student - ISLAIB  
Module: Web Application Security  
Academic Year: 2025/2026 
