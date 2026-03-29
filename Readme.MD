# 🩸 Blood Bank Management System

> A full-stack web application for managing blood donation and requests within a university department, built with Python, Streamlit, and MySQL.

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.x-red?style=flat-square&logo=streamlit)
![MySQL](https://img.shields.io/badge/MySQL-8.0-orange?style=flat-square&logo=mysql)
![Plotly](https://img.shields.io/badge/Plotly-5.x-green?style=flat-square&logo=plotly)

---

## 📌 Overview

The **Blood Bank Management System** is a DBMS project developed for the Department of Computer Science & Engineering at NITER. It digitizes the process of blood donation and blood requests among 73 students of CSE Batch 04, enabling real-time tracking, role-based access, and an instant notification system.

---

## ✨ Features

### 🔐 Authentication
- Secure login with dynamic role detection
- Role label updates automatically — **Student / Donor / Patient / Donor & Patient** based on activity

### 🩸 Blood Stock Management
- Real-time blood group availability tracking
- Color-coded status — ✅ Good / ⚠️ Low / ❌ Empty

### 📋 Blood Request System
- Any student can submit a blood request
- Admin can Approve / Reject / Fulfill requests
- Blood stock auto-updates on approval

### 🔔 Notification System
- When a patient requests blood, **all 73 students are notified**
- Matching blood group donors receive an urgent alert with **"I Can Donate"** button
- Non-matching students receive an awareness message
- Admin and patient receive instant status updates on every action

### 📊 Analytics Dashboard
- Interactive Plotly charts — Donut, Bar, Line, Radial
- Blood group distribution, donation trends, request status overview

### 💉 Donor Management
- Track donation history and eligibility
- Admin can record new donations
- Donors can update their own eligibility status with reason

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit + Custom CSS (Glassmorphism) |
| Backend | Python 3.10+ |
| Database | MySQL 8.0 |
| Charts | Plotly |
| Data Processing | Pandas |
| DB Connector | mysql-connector-python |

---

## 🗃️ Database Schema

```
blood_bank_db
├── users               → id, username, password, role, created_at
├── students            → id, user_id, name, roll, age, gender, blood_group, phone, address
├── donors              → id, student_id, last_donation_date, total_donations, is_eligible
├── patients            → id, student_id, hospital, reason
├── blood_stock         → id, blood_group, units_available, last_updated
├── donations           → id, donor_id, blood_group, units, donation_date, notes
├── blood_requests      → id, patient_id, blood_group, units_needed, status, request_date
└── notifications       → id, from_user_id, to_user_id, request_id, message, is_read, created_at
```

---

## 📁 Project Structure

```
Blood_Bank/
├── app.py                  # Main application entry point
├── db.py                   # Database connection & query handler
├── styles.py               # Custom CSS & animations
├── blood_bank_db.sql       # Complete database schema + data
├── README.md               # Project documentation
└── views/
    ├── dashboard.py        # Admin dashboard with charts
    ├── stock.py            # Blood stock page
    ├── students.py         # All students management
    ├── donors.py           # Donor management
    ├── patients.py         # Patient management
    ├── requests.py         # Blood request & volunteer system
    ├── reports.py          # Analytics & reports
    ├── donations.py        # Donation records
    ├── my_donations.py     # Student personal donation page
    ├── find_donor.py       # Search donors by blood group
    ├── notifications.py    # Notification system
    └── table_helper.py     # Custom HTML table renderer
```

---

## ⚙️ Installation & Setup

### Prerequisites
- Python 3.10+
- MySQL 8.0+
- MySQL Workbench (optional)

### Step 1 — Clone the repository
```bash
git clone https://github.com/arnobbiswasantu4049/blood-bank-management-system-cse04.git
cd blood-bank-management-system-cse04
```

### Step 2 — Install dependencies
```bash
pip install streamlit
pip install mysql-connector-python
pip install plotly
pip install pandas
```

### Step 3 — Setup the database
Open MySQL Workbench and run the SQL file:
```
blood_bank_db.sql
```
This will create the database, all 8 tables, and insert real data for 73 students.

### Step 4 — Configure database connection
Open `db.py` and update your MySQL credentials:
```python
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="your_password",   # ← Update here
        database="blood_bank_db"
    )
```

### Step 5 — Run the application
```bash
python -m streamlit run app.py
```
The app will open at `http://localhost:8501`

---

## 🔑 Default Login Credentials

| Role | Username | Password |
|---|---|---|
| Admin | `admin` | `admin123` |
| Student | `cs2304049` | `pass049` |
| Student | `cs2304022` | `pass022` |
| Student | `cs2304007` | `pass007` |

> **Note:** All student passwords follow the pattern `pass` + last 3 digits of roll number.
> Example: Roll `CS 2304049` → Password `pass049`

---

## 📊 Blood Group Distribution (73 Students)

| Blood Group | Count |
|---|---|
| B+ | 34 |
| O+ | 22 |
| A+ | 10 |
| AB+ | 3 |
| O- | 2 |
| A- | 1 |
| B- | 1 |

---

## 🔄 Blood Request Flow

```
Patient submits blood request
        ↓
All 73 students notified instantly
  ├── Matching donors → "Your blood group matches! I Can Donate" button
  └── Others → "Please spread the word" awareness message
        ↓
Donor clicks "I Can Donate"
  ├── Admin notified → "Donor X volunteered!"
  └── Patient notified → "A donor has volunteered!"
        ↓
Admin reviews → Approve / Reject / Fulfill
(Blood stock auto-updates on approval)
        ↓
Patient receives final status notification
```

---

## 👥 User Roles

### 👑 Admin
- Manage all 73 students, donors, and patients
- Approve / Reject / Fulfill blood requests
- Record new donations and update blood stock
- View analytics, charts, and reports

### 💉 Student (as Donor)
- View real-time blood stock availability
- Receive notifications when blood is needed
- Click **"I Can Donate"** to volunteer
- Track personal donation history
- Update own eligibility status

### 🏥 Student (as Patient)
- Submit blood requests
- Track request status in real-time
- Receive instant notifications on approval/rejection
- Search for eligible donors by blood group

> A single student can act as both **Donor** and **Patient** simultaneously. The role label updates automatically based on activity.

---

## 🎨 UI Design

- **Theme:** Dark glassmorphism with blood-red accent
- **Animations:** Heartbeat icon, fade-in, slide-in, shimmer effects
- **Charts:** Interactive Plotly charts — Donut, Bar, Line, Radial/Polar
- **Tables:** Custom HTML tables matching the dark background
- **Font:** Poppins (Google Fonts)

---

## 📚 Academic Information

| Field | Details |
|---|---|
| Course | Database Management Systems (DBMS) |
| Department | Computer Science & Engineering |
| Institution | National Institute of Textile Engineering & Research (NITER) |
| Batch | CSE — 04 |
| Level | 02 |
| Term | 02 |

### Supervised By
**Umme Sara**
Assistant Professor, Department of Computer Science & Engineering, NITER

### Developed By

| Name | Roll |
|---|---|
| Arnob Biswas Antu | CS-2304049 |

---

## 📬 Contact

**Arnob Biswas Antu**
📧 arnobbiswasantuncs13@gmail.com
🏫 NITER — Department of CSE, Batch 04

---

<div align="center">
  <b>🩸 Built with ❤️ to save lives — one drop at a time.</b>
</div>