# Prisoner Management System

# Prisoner Management System

## Overview

The Prisoner Management System is a desktop-based application developed to efficiently manage prisoner records within a correctional facility. The system helps administrators maintain prisoner information, perform record updates, and manage prison data through a user-friendly interface.

This project demonstrates the use of Java programming, database connectivity, and graphical user interface development for real-world record management applications.

---

## Features

* Add new prisoner records
* View prisoner details
* Update prisoner information
* Delete prisoner records
* Search prisoners by ID or name
* Manage prison database efficiently
* User-friendly graphical interface
* Secure data storage using MySQL

---

## Technologies Used

* Java
* Java Swing
* JDBC (Java Database Connectivity)
* MySQL
* Eclipse IDE

---

## System Modules

### Prisoner Registration

Allows administrators to add new prisoner details into the database.

### Prisoner Records Management

View, update, and delete prisoner information.

### Search Functionality

Quick retrieval of prisoner records using unique identifiers.

### Database Management

Stores and manages prisoner information securely using MySQL.

---

## Project Structure

```text
PrisonerManagementSystem/
├── src/
│   ├── Main.java
│   ├── Prisoner.java
│   ├── DatabaseConnection.java
│   └── GUI Components
├── database/
│   └── prison_management.sql
└── README.md
```

---

## Database Schema

### Prisoner Table

| Field Name     | Data Type |
| -------------- | --------- |
| Prisoner_ID    | INT       |
| Name           | VARCHAR   |
| Age            | INT       |
| Gender         | VARCHAR   |
| Crime          | VARCHAR   |
| Sentence_Years | INT       |
| Admission_Date | DATE      |

---

## Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/PrisonerManagementSystem.git
```

### Configure MySQL

1. Create a database named:

```sql
CREATE DATABASE prison_management;
```

2. Import the SQL file.

3. Update database credentials in the Java code.

### Run Application

1. Open project in Eclipse.
2. Add MySQL JDBC Connector.
3. Run `Main.java`.

---

## Learning Outcomes

Through this project, I gained experience in:

* Object-Oriented Programming (OOP)
* Java Swing GUI Development
* Database Design
* JDBC Connectivity
* CRUD Operations
* Exception Handling
* Software Development Lifecycle (SDLC)

---

## Future Enhancements

* User Authentication
* Role-Based Access Control
* Prison Staff Management
* Visitor Management System
* Report Generation
* Data Analytics Dashboard

---

## Author

**Arun H**

B.E. Computer Science Engineering
ACS College of Engineering

GitHub: https://github.com/ArunRam12-tech

---

⭐ Feel free to explore, use, and improve this project.

