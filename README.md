# Book Management System

A console-based Book Management System developed using Python, Object-Oriented Programming (OOP), and MySQL.

## Project Overview

The Book Management System is a Python-based application designed to manage book records efficiently. It allows users to add new books, view existing records, update book information, and delete books from the MySQL database.

The application uses Python classes to organise book management operations and MySQL to store book information.

## Technologies Used

- **Programming Language:** Python
- **Database:** MySQL
- **Database Connectivity:** MySQL Connector
- **Programming Concepts:** Object-Oriented Programming (OOP)
- **SQL:** MySQL Queries

## Features

- Add new book records.
- View all available book records.
- Update existing book details.
- Delete book records using their ID.
- Validate book title.
- Validate author name.
- Validate book price.
- Store book information in a MySQL database.
- Manage database connections using a separate Database class.

## Project Structure

```text
BookManagement/
│
├── book.py
├── book_manager.py
├── database.py
├── database.sql
├── .gitignore
└── README.md
```

## Database Configuration

**Database Name:** bookdb

**Table Name:** books

| Column | Data Type | Description |
|---|---|---|
| id | INT | Primary key, auto increment |
| title | VARCHAR(100) | Book title |
| author | VARCHAR(100) | Author name |
| price | DECIMAL(10,2) | Book price |
| available_platform | VARCHAR(100) | Available platform |

### Database Setup

1. Install MySQL.
2. Open MySQL Workbench.
3. Execute the SQL commands from `database.sql`.
4. Ensure the database connection settings match your local MySQL configuration.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/charitha-reddy24/BookManagementSystem
```

### 2. Navigate to the Project

```bash
cd BookManagement
```

### 3. Create a Virtual Environment

```bash
py -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
py -m pip install mysql-connector-python
```

### 6. Configure Database Connection

Configure your MySQL connection in `database.py`.

Use your local database credentials and make sure the database name and port match your MySQL configuration.

Do not upload actual database passwords or other sensitive credentials to GitHub.

### 7. Run the Application

```bash
py book_manager.py
```

## Application Workflow

1. The BookManager class initialises the Database class.
2. The Database class establishes a connection with MySQL.
3. The user provides book information.
4. Python validates the entered information.
5. SQL queries perform the required database operations.
6. MySQL stores or retrieves the book records.
7. The application displays the operation results.

## Python Classes

### Database Class

Responsible for establishing a connection with the MySQL database.

### BookManager Class

Responsible for performing book management operations:

- Add book
- View books
- Update book
- Delete book

## Author

**Project:** Book Management System

**Programming Language:** Python

**Database:** MySQL