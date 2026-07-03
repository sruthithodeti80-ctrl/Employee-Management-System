from django.shortcuts import render
from .models import Student

def home(request):

    # Querying from default SQLite database
    student_objects = Student.objects.all()


    data = {
    "students": ["John", "Ram", "Krishna", "David", "Charan"],
    "marks": 90,
    "name": "Guru",
    "course": "Django",
    "duration": "12 Hours",
    "age" : 21,
    "students": student_objects,
    }
    return render(request, "home.html",data
)