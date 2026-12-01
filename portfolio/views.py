
from django.shortcuts import render, redirect
from .models import Profile, Education, Skill, Project, Experience, ContactMessage


def home(request):
    profile = Profile.objects.first()
    skills = Skill.objects.all()[:4]
    projects = Project.objects.all()[:3]

    context = {
        'profile': profile,
        'skills': skills,
        'projects': projects,
    }

    return render(request, 'portfolio/home.html', context)


def about(request):
    profile = Profile.objects.first()
    return render(request, 'portfolio/about.html', {'profile': profile})


def education(request):
    educations = Education.objects.all()
    return render(request, 'portfolio/education.html', {'educations': educations})


def skills(request):
    skills = Skill.objects.all()
    return render(request, 'portfolio/skills.html', {'skills': skills})


def projects(request):
    projects = Project.objects.all()
    return render(request, 'portfolio/projects.html', {'projects': projects})


def experience(request):
    experiences = Experience.objects.all()
    return render(request, 'portfolio/experience.html', {'experiences': experiences})


def contact(request):
    if request.method == 'POST':
        ContactMessage.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            subject=request.POST.get('subject'),
            message=request.POST.get('message'),
        )
        return redirect('contact')

    return render(request, 'portfolio/contact.html')
