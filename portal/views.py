from django.shortcuts import render

def home(request):
    return render(request, "portal/index.html")

def about(request):
    return render(request, "portal/about.html")

def add_student(request):
    return render(request, "portal/add-student.html")

def courses(request):
    return render(request, "portal/course.html")

def contact(request):
    return render(request, "portal/contact.html")
