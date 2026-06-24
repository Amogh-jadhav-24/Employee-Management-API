# Employee Management API
A simple Employee Management REST API built using FastAPI and Python. This project demonstrates CRUD (Create, Read, Update, Delete) operations and serves as an introduction to backend development with FastAPI.

## Features

* Add Employee
* View All Employees
* View Employee by ID
* Update Employee Details
* Delete Employee
* Interactive API Documentation with Swagger UI

## Technologies Used

* Python
* FastAPI
* Uvicorn

## Project Structure

```text
EmployeeAPI/
│
├── main.py
├── requirements.txt
└── README.md
```

## Installation

### 1. Clone the Repository

```bash
git clone <your-github-repository-link>
cd EmployeeAPI
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install fastapi uvicorn
```

Or if using requirements.txt:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
uvicorn main:app --reload
```

Server will start at:

```text
http://127.0.0.1:8000
```

## API Documentation

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

ReDoc:

```text
http://127.0.0.1:8000/redoc
```

## API Endpoints

| Method | Endpoint       | Description        |
| ------ | -------------- | ------------------ |
| GET    | /              | Home Route         |
| GET    | /employees     | Get All Employees  |
| POST   | /employee      | Add Employee       |
| GET    | /employee/{id} | Get Employee by ID |
| PUT    | /employee/{id} | Update Employee    |
| DELETE | /employee/{id} | Delete Employee    |

## Sample Employee Data

```json
{
  "id": 1,
  "name": "Amogh",
  "department": "IT"
}
```

## Author

Amogh Jadhav

Learning FastAPI and Backend Development 🚀
