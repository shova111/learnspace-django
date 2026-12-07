from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm

from .models import Course, Lesson
from .forms import RegistrationForm


def home(request):
    courses = Course.objects.select_related("teacher").all()
    return render(request, "courses/home.html", {"courses": courses})


def course_detail(request, pk):
    course = get_object_or_404(
        Course.objects.select_related("teacher"), pk=pk
    )
    return render(request, "courses/course_detail.html", {"course": course})


def lesson_detail(request, pk):
    lesson = get_object_or_404(
        Lesson.objects.select_related("course"), pk=pk
    )
    return render(request, "courses/lesson_detail.html", {"lesson": lesson})


def register(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = RegistrationForm()

    return render(request, "courses/register.html", {"form": form})


def user_login(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            login(request, form.get_user())
            return redirect("home")
    else:
        form = AuthenticationForm()

    return render(request, "courses/login.html", {"form": form})

@login_required
def dashboard(request):
    profile = request.user.profile

    if profile.role == "teacher":
        courses = Course.objects.filter(teacher=request.user)
        return render(
            request,
            "courses/teacher_dashboard.html",
            {"courses": courses},
        )

    courses = Course.objects.all()

    return render(
        request,
        "courses/student_dashboard.html",
        {"courses": courses},
    )
