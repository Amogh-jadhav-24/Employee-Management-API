from fastapi import FastAPI

app = FastAPI()

employees = []

# Route
@app.get("/")
def home():
    return {"message": "Employee Management API Running"}

# Get All Employees
@app.get("/employees")
def get_employees():
    return employees

# Add Employee
@app.post("/employee")
def add_employee(id: int, name: str, department: str):

    employee = {
        "id": id,
        "name": name,
        "department": department
    }

    employees.append(employee)

    return {
        "message": "Employee Added Successfully",
        "employee": employee
    }

# Get Single Employee
@app.get("/employee/{employee_id}")
def get_employee(employee_id: int):

    for employee in employees:
        if employee["id"] == employee_id:
            return employee

    return {"message": "Employee Not Found"}

# Update Employee
@app.put("/employee/{employee_id}")
def update_employee(employee_id: int, name: str, department: str):

    for employee in employees:
        if employee["id"] == employee_id:

            employee["name"] = name
            employee["department"] = department

            return {
                "message": "Employee Updated Successfully",
                "employee": employee
            }

    return {"message": "Employee Not Found"}

# Delete Employee
@app.delete("/employee/{employee_id}")
def delete_employee(employee_id: int):

    for employee in employees:
        if employee["id"] == employee_id:

            employees.remove(employee)

            return {
                "message": "Employee Deleted Successfully"
            }

    return {"message": "Employee Not Found"}
