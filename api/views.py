# from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import About, Skill, Project, ContactMessage


# from django.shortcuts import render

def index(request):
    return render(request, "index.html")


def index(request):
    about = About.objects.first()
    skills = Skill.objects.all()
    projects = Project.objects.all()[:3]  # show 3 recent projects
    return render(request, "index.html", {"about": about, "skills": skills, "projects": projects})

def projects(request):
    projects = Project.objects.all()
    return render(request, "projects.html", {"projects": projects})

def contact(request):
    if request.method == "POST":
        name = request.POST["name"]
        email = request.POST["email"]
        message = request.POST["message"]
        ContactMessage.objects.create(name=name, email=email, message=message)
        return redirect("contact")
    return render(request, "contact.html")

# def about(request):
#     about = About.objects.all()
#     return render(request, "about.html", {"about": about})

def about(request):
    about = About.objects.first()  # Get the first About instance
    context = {'about': about}
    return render(request, 'about.html', context)