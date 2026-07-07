from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


# Signup Page
def signup(request):

    if request.method == "POST":

        username = request.POST["username"]
        password = request.POST["password"]

        User.objects.create_user(
            username=username,
            password=password
        )

        return redirect("login")

    return render(request, "signup.html")


# Login Page
def user_login(request):

    if request.method == "POST":

        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(
            username=username,
            password=password
        )

        if user:
            login(request, user)
            return redirect("welcome")

    return render(request, "login.html")


# Welcome Page
@login_required
def welcome(request):

    if "visit_count" not in request.session:
        request.session["visit_count"] = 1
    else:
        request.session["visit_count"] += 1

    return render(request, "welcome.html")


# Logout
def user_logout(request):

    logout(request)

    return redirect("login")