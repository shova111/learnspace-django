from django.contrib.auth.views import LogoutView
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("dashboard/", views.dashboard, name="dashboard"),

    # Course pages
    path("course/<int:pk>/", views.course_detail, name="course_detail"),
    path("lesson/<int:pk>/", views.lesson_detail, name="lesson_detail"),

    # Authentication pages
    path("register/", views.register, name="register"),
    path("login/", views.user_login, name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
]
