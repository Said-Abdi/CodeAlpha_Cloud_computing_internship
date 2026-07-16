# ☁️ Cloud-Based Bus Pass System

[![Python Version](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)
[![Flask Version](https://img.shields.io/badge/flask-3.0.2-green.svg)](https://flask.palletsprojects.com/)
[![Tests Status](https://img.shields.io/badge/tests-3%20passed-brightgreen.svg)]()

A robust, enterprise-grade, and modular web application developed as part of the **CodeAlpha Cloud Computing Internship** program. This project showcases practical implementation of cloud computing concepts, relational database integrity, secure user authentication, automatic pricing rules, and highly scalable cloud architecture patterns.

---

## 📋 Project Overview & Internship Objectives

This project was developed during the **CodeAlpha Cloud Computing Internship** to demonstrate practical knowledge of cloud-native application development, including reliability, high availability, stateless architecture, data security, and scalability principles.

### Key Assessment Criteria Addressed:
* **Online Booking:** A clean, responsive interface powered by Bootstrap 5, allowing passengers to effortlessly book passes.
* **Loss & Theft Prevention:** High ACID-compliant transactional database structure utilizing unique, cryptographically secure Ticket IDs (UUID) to prevent forgery.
* **Incorrect Pricing Mitigation:** Strict server-side validation of pricing policies and discounts (Student/Senior tiers) to prevent client-side HTML manipulation.
* **Scalability & High Traffic Support:** Statelessly designed application layer primed for horizontal scaling and automated server provisioning.
* **Robust Testing:** Automatic validation of core functions (pricing algorithms, user state) using `pytest`.

---

## ✨ Features

### 👤 Passenger Portal
* **Secure Registration & Authentication:** Secure session creation using Flask-Login with password hashing.
* **Dynamic Booking Board:** Live visual of available routes, seat availability, and base fare listings.
* **E-Pass Generator:** Creates a highly secure, printable Boarding Pass with a unique ticket identifier.
* **Smart Fare Estimation:** Real-time Javascript-based price feedback on selection of student or senior citizen category before submission.

### 🔑 Administrator Portal
* **Real-time Booking Audits:** Comprehensive dashboard lists every transaction, passenger tier, and final paid price.
* **Dynamic Fleet Management:** Instant creation of new bus route instances, custom base prices, and seat capacities.
* **Security & Role Gatekeeping:** Strict middleware filters block unauthorized users from accessing backend endpoints or views.

---

## 🛠️ Technology Stack

* **Backend Framework:** Python 3.13 & Flask (Modular Application Factory design)
* **Database Layer:** SQLAlchemy ORM with SQLite (Local dev) / PostgreSQL (Production ready)
* **Frontend Design:** HTML5, CSS3, JavaScript, and Bootstrap 5 CDN
* **User Session Management:** Flask-Login
* **Testing Suite:** Pytest
* **Production Server:** Gunicorn (WSGI HTTP Server)

---
## 🗺️ Architecture Diagram

```text
                ┌────────────────────────┐
                │     Cloud Route 53     │
                └───────────┬────────────┘
                            │
                            ▼
                ┌────────────────────────┐
                │ Application Load Balancer │
                └─────┬────────────┬─────┘
                      │            │
         ┌────────────▼───┐   ┌────▼────────────┐
         │   EC2 Server 1 │   │   EC2 Server 2 │
         └────────────┬───┘   └────┬────────────┘
                      │            │
                      └─────┬──────┘
                            ▼
                ┌────────────────────────┐
                │ PostgreSQL (AWS RDS)   │
                └────────────────────────┘
```
## 📁 Project Structure

```text
Cloud-Bus-Pass-System/
│
├── app.py                  # Main Application Entry Point & DB Seeding
├── extensions.py           # Shared Database Instance (Prevents Circular Imports)
├── config.py               # Dynamic Cloud/Local Environment Settings
├── requirements.txt        # Python Application Dependencies
├── .gitignore               # Files to exclude from Git control
├── README.md               # Documentation
│
├── database/
│   └── bus.db              # SQLite Local Database (Created automatically)
│
├── screenshots/            # Project UI screenshots for README visual presentation
│   ├── dashboard.png       # Passenger dashboard image
│   ├── bus_booking.png     # Booking form image
│   ├── boarding_pass.png   # Generated boarding pass image
│   └── admin.png                # Admin panel console image
│
├── models/                 # Database Table Schemas
│   ├── user.py             # User accounts & secure password hashing
│   ├── bus.py              # Active buses, capacity & seating records
│   └── booking.py          # Booked e-passes with UUID validation
│
├── routes/                 # Blueprint Controllers (Application Logics)
│   ├── auth.py             # User Register, Login, and Session Logout
│   ├── booking.py          # Dashboard routes, Booking forms, & Ticket creation
│   └── admin.py            # Admin Dashboard & Fleet Additions
│
├── utils/                           # Helper modules & logic locks
│   ├── pricing.py                # Multi-tier server-side pricing algorithm
│   └── ticket_generator.py   # Cryptographically secure UUID unique pass code generator
│
├── templates/              # HTML layout structures
│   ├── index.html          # Base master layout containing global CDNs
│   ├── login.html          # User sign-in page
│   ├── register.html       # Sign-up page with role definitions
│   ├── dashboard.html      # Passenger hub & real-time booking table
│   ├── booking.html        # Secure booking form with price estimator
│   ├── ticket.html         # Printable digital Boarding Pass Card
│   └── admin.html          # Admin Panel for analytics & route management
│
└── tests/                        # Automated Test Suite
    ├── test_booking.py     # Verifies pricing logic & UUID uniqueness
    └── test_login.py       # Tests user creation & password hash accuracy
...
```
---
## 📸 Screenshots

### 1. Passenger Dashboard (Route Directory)
The main portal where logged-in passengers can browse active bus services, monitor seat availability in real time, and access their digital ticket cache.
![Passenger Dashboard](screenshots/dashboard.png)

### 2. Secure E-Pass Booking Portal
A secure booking form containing an interactive, client-side fare estimator that reflects selected discount categories before server-side transaction execution.
![Bus Booking](screenshots/bus_booking.png)

### 3. Printable Boarding Pass Card
A cryptographically secure, high-visibility digital boarding pass containing the unique transactional `Ticket ID` generated by the backend database.
![Boarding Pass](screenshots/boarding_pass.png)

### 4. System Administration Console
An administrative command center featuring fleet configuration tools and real-time transaction audit streams to prevent pricing fraud.
![Admin Panel](screenshots/admin_panel.png)

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/Said-Abdi/Cloud_Bus_Pass_System.git
cd Cloud-Bus-Pass-System
```

### 2. Create Virtual Environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux/macOS

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Application

```bash
python app.py
```
## ☁️ Cloud Concepts Demonstrated

- Scalability
- Reliability
- Load Balancing
- Stateless Application Design
- Database Persistence
- Horizontal Scaling

## 🚀 Future Improvements

- QR Code based ticket verification
- Online payment integration
- Email/SMS ticket confirmation
- Docker containerization
- Kubernetes deployment
- AWS Auto Scaling
- Redis caching


## 🚀 Cloud Deployment (Render)
This project is configured to run smoothly on the Render cloud platform:

Create an account on Render and link your GitHub account.

Create a New Web Service and select your Cloud_Bus_Pass_System repository.

Set the following configurations:

Environment: Python

Build Command: pip install -r requirements.txt

Start Command: gunicorn app:create_app()

Click Deploy Web Service.


### 👨‍💻 Developer

**Said Abdisalam Ali**

Developed by Said Abdisalam Ali as part of the CodeAlpha Cloud Computing Internship.

### 📄 License

This project was developed for educational purposes as part of the CodeAlpha Cloud computing Internship.
