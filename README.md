# Complaint Management System

## Project Overview
The Complaint Management System is a backend REST API project developed using **Python FastAPI** and **MySQL**.
It allows users to register, log in, and raise complaints, while administrators can view all complaints and update their status.
This project demonstrates backend fundamentals such as REST API design, database integration, validation, and CRUD operations.

---

## Tech Stack
- Python (FastAPI)
- MySQL
- SQLAlchemy ORM
- Pydantic
- Swagger UI

---

## Features

### User Features
- Register user
- Login user
- Create complaints
- View own complaints
- Track complaint status

### Admin Features
- View all complaints
- Update complaint status

---

## API Endpoints

### User APIs
- **POST** `/users/register` – Register a new user  
- **POST** `/users/login` – Login user  

### Complaint APIs
- **POST** `/complaints` – Create a complaint  
- **GET** `/complaints/user/{user_id}` – View complaints by a specific user  
- **GET** `/complaints` – View all complaints (Admin)  
- **PUT** `/complaints/{complaint_id}` – Update complaint status (Admin)  

---

## Database Setup

### Step 1: Create Database
Open **MySQL Workbench**, login with your credentials, and run:
```sql
CREATE DATABASE complaint_db;
````

### Step 2: Database Tables

#### Users Table

```sql
CREATE TABLE users (
  id INT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(100),
  email VARCHAR(100) UNIQUE,
  password VARCHAR(100)
);
```

#### Complaints Table

```sql
CREATE TABLE complaints (
  id INT PRIMARY KEY AUTO_INCREMENT,
  user_id INT,
  title VARCHAR(200),
  description TEXT,
  status ENUM('OPEN','IN_PROGRESS','RESOLVED'),
  created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES users(id)
);
```

> Note: Tables are automatically created by SQLAlchemy when the application runs.

---

## How to Run the Project (Beginner Friendly)

### Step 1: Install Required Software

Make sure the following are installed:

* Python (version 3.9 or above)
* MySQL Server
* MySQL Workbench

---

### Step 2: Open Project Folder

1. Extract the project ZIP file
2. Open the extracted folder
3. Click on the address bar
4. Type `cmd` and press **Enter**

---

### Step 3: Install Dependencies

Run the following command:

```bash
pip install -r requirements.txt
```

---

### Step 4: Run the Application

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

If successful, you will see:

```
Uvicorn running on http://127.0.0.1:8000
```

---

### Step 5: Open Swagger API Documentation

Open your browser and go to:

```
http://127.0.0.1:8000/docs
```

You can test all APIs directly from Swagger UI (no Postman required).

---

## Sample API Testing Flow (Using Swagger)

1. Register User – `/users/register`
2. Login User – `/users/login`
3. Create Complaint – `/complaints`
4. View User Complaints – `/complaints/user/{user_id}`
5. View All Complaints – `/complaints`
6. Update Complaint Status – `/complaints/{complaint_id}`

---

## Screenshots

All API testing screenshots are available inside the **screenshots/** folder in this repository.

---

## Notes

* Passwords are stored in plain text for simplicity.
* Authentication (JWT / Security) is not implemented.
* This project focuses only on backend development concepts.

---

## Conclusion

This project demonstrates a simple and clean backend Complaint Management System using FastAPI and MySQL.
It is suitable for academic submission and for understanding backend REST API development.

```
