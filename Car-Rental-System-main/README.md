# Car-Rental-System

## Overview

The Car Rental Management System database has been designed to manage a car rental business effectively. It captures and arranges data related to customers, vehicles, bookings, staff, insurance policies, and payments. This database will provide a formal way of handling important activities: recording customer information, car availability and status, car rental bookings, processing of payment, and insurance records.

The system assumes the following key functionalities and processes:

- **Customer Management:** Information about customers, including their contact details, is stored and maintained.
- **Car Inventory:** The database tracks car details such as model, year, mileage, and current status (e.g., Available, Rented, Maintenance).
- **Rental Bookings:** Each booking links a customer to a car, tracks the rental duration, and calculates the total cost.
- **Staff Details:** Employee information is maintained for handling bookings and managing operations.
- **Insurance Records:** Details about insurance providers, coverage types, and expiry dates are recorded for each vehicle.
- **Payments:** Payment records include transaction details like status, payment method, and amount.
- **User Accounts and Roles:** The system manages user access through user accounts and user groups, defining roles such as administrator, employee, customer, and technical staff, each with specific permissions and access levels.

This database is designed to ensure data consistency by using primary and foreign key constraints, alongside validations and data types tailored for each entity. The system enables management to efficiently retrieve information, generate reports, and analyse trends using complex queries, helping the business make informed decisions.

---

## 📊 Entity Relationship Diagram

![ERD](Screenshots/ERD.png)

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Application logic |
| Tkinter | Desktop GUI framework |
| Supabase | Cloud-hosted PostgreSQL database |
| PostgreSQL | Relational database engine |
| PL/pgSQL | Stored functions, procedures and trigger |
| REST API | Communication between GUI and database |
| Pillow | Logo image rendering in the GUI |

---

## ✨ Features of the UI

- **Login & Sign Up** — Authenticates users against the `Users` table in the database. New accounts created via Sign Up are inserted directly into the database and assigned a role.
- **Role-Based Access Control** — Each user group sees a different set of pages and has different levels of write access depending on their role:

| Role | Pages Accessible | Write Access |
|---|---|---|
| Administrator | All pages | All 8 tables |
| Employee | Dashboard, Booking, Car, Customer, Functions | Booking, Car |
| Customer | Dashboard, Car, Booking, Payment | View only |
| Technical Staff | Dashboard, Car, Functions | Car only |

- **Live Dashboard** — Displays real-time record counts for all 8 tables fetched directly from Supabase, each card is clickable to navigate to that table.
- **Full CRUD Operations** — Insert, edit, and delete records across all tables. Smart dropdowns are shown automatically for constrained fields (e.g. car status, payment method).
- **Auto-generated Primary Keys** — All primary keys are SERIAL and auto-assigned by the database on insert — no manual ID entry required.
- **Live Search** — Filters table rows across all columns instantly as you type.
- **Functions & Procedures Panel** — Call all stored database functions and procedures directly from the GUI with dedicated input fields and live result display.
- **Roles & Permissions Panel** — Visual matrix showing which tables each role can access and what operations (SELECT, INSERT, UPDATE, DELETE) are permitted.
- **Resizable Sidebar** — Drag the divider between the sidebar and content area to resize the navigation panel.
- **Scrollable Sidebar** — Scroll through navigation items using the mouse wheel when content overflows.
- **User Badge** — Displays the logged-in username and role name inside the sidebar at all times.
- **Logout** — Clears the current session and returns to the login screen.
- **DPI-Aware Rendering** — Sharp, crisp display on Windows high-DPI and 4K screens.

---

## 🚀 How to Run

### Dependencies

Ensure Python 3 is installed, then install the required packages:

```bash
pip install requests Pillow
```

> Tkinter is built into Python — no additional install needed.

### Setting Up — Cloning the Repository

**Step 1 — Clone the repo:**

```bash
git clone https://github.com/your-username/car-rental-management-system.git
cd car-rental-management-system
```

**Step 2 — Set up the database** by running the SQL files in this exact order inside the [Supabase SQL Editor](https://supabase.com/dashboard):

```
1. sql/Tables' Creation.sql
2. sql/DML.sql
3. sql/EnabeSyncAutoIncrement.sql
4. sql/Roles and permissions.sql
5. sql/Procedures, Trigger & Functions.sql
```

**Step 3 — Run the app:**

```bash
python src/main.py
```

**Step 4 — Connect to Supabase** on first launch:
1. Click **⚙ Settings** in the sidebar
2. Enter your **Supabase Project URL** and **anon/public API Key**
   - Found at: Supabase Dashboard → Settings → API Keys
3. Click **Save & Connect**

**Step 5 — Log in** using a seeded account or create a new one via Sign Up:

| Username | Password | Role |
|---|---|---|
| admin | admin@123 | Administrator |
| alice.miller | amiller123 | Employee |
| john.doe | johnd123 | Customer |
| tech_staff | techstaff@123 | Technical Staff |

---

## 📸 Screenshots

### Supabase Schema
![Supabase Schema](Screenshots/supabase-schema.png)

### Login & Sign Up Page
![Login Page](Screenshots/LoginSignUpPage.png)

### Dashboard
![Dashboard](Screenshots/DashboardPage.png)

### Table Editing
![Table Editing](Screenshots/TableEditingPage.png)

### Roles & Permissions
![Roles and Permissions](Screenshots/Roles&PermissionsPage.png)

### Advanced SQL — Functions & Procedures
![Advanced SQL](Screenshots/AdavancedSQLPage.png)
