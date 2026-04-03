
from application.salary import calculate_salary
from application.db.people import get_employees
from datetime import datetime

if __name__ == '__main__':
    print("Accounting")
    current_date = datetime.now()
    print(f"Дата:{current_date}")
    employees = get_employees()
    print(f"Employees:{employees}")
    salary = calculate_salary()
    print(f"Salary:{salary}")