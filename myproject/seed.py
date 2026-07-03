import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from django.core.management import call_command
from django.contrib.auth.models import User
from student.models import Student
from employee.models import Employee

def main():
    print("=" * 60)
    print("[*] STARTING DATABASE INITIALIZATION & MIGRATIONS")
    print("=" * 60)

    # 1. Run migrations
    print("\n[1] Applying database migrations...")
    call_command('makemigrations')
    call_command('migrate')
    print("[+] Database migrations applied successfully.")

    # 2. Create superuser
    print("\n[2] Checking superuser configuration...")
    superuser_username = 'admin'
    superuser_pass = 'admin123'
    superuser_email = 'admin@example.com'

    if not User.objects.filter(username=superuser_username).exists():
        print(f"    -> Creating superuser '{superuser_username}'...")
        User.objects.create_superuser(
            username=superuser_username,
            password=superuser_pass,
            email=superuser_email
        )
        print(f"[+] Superuser '{superuser_username}' created successfully!")
    else:
        print(f"    -> Superuser '{superuser_username}' already exists.")

    # 3. Seed Students
    print("\n[3] Seeding student database...")
    students_data = [
        {"name": "Alice Johnson", "age": 20, "course": "Django Web Development", "rollnumber": "STD001"},
        {"name": "Bob Smith", "age": 22, "course": "Advanced Python Programming", "rollnumber": "STD002"},
        {"name": "Charlie Brown", "age": 21, "course": "React & Django Full-Stack", "rollnumber": "STD003"},
        {"name": "David Miller", "age": 23, "course": "Database Design & SQL", "rollnumber": "STD004"},
        {"name": "Eva Davis", "age": 20, "course": "Introduction to Git", "rollnumber": "STD005"}
    ]

    # Clean old students
    Student.objects.all().delete()
    for student_info in students_data:
        Student.objects.create(**student_info)
    print(f"[+] Seeded {len(students_data)} student records.")

    # 4. Seed Employees
    print("\n[4] Seeding employee database...")
    employees_data = [
        {"name": "John Doe", "email": "john.doe@company.com", "department": "IT", "salary": 85000.00},
        {"name": "Jane Smith", "email": "jane.smith@company.com", "department": "HR", "salary": 72000.00},
        {"name": "Alex Johnson", "email": "alex.johnson@company.com", "department": "Finance", "salary": 90000.00},
        {"name": "Sarah Connor", "email": "sarah.connor@company.com", "department": "IT", "salary": 95000.00},
        {"name": "Bruce Wayne", "email": "bruce.wayne@company.com", "department": "General", "salary": 120000.00}
    ]

    # Clean old employees
    Employee.objects.all().delete()
    for emp_info in employees_data:
        Employee.objects.create(**emp_info)
    print(f"[+] Seeded {len(employees_data)} employee records.")

    print("\n" + "=" * 60)
    print("[*] DATABASE SEEDING COMPLETED SUCCESSFULLY!")
    print("=" * 60)

if __name__ == '__main__':
    main()
