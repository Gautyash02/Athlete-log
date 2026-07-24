from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.db.models import Avg
from datetime import date, timedelta
from django.http import HttpResponse
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors
import json
import calendar
from datetime import datetime

from .forms import (
    RegisterForm,
    AthleteLogForm,
    UserUpdateForm,
    ProfileUpdateForm,
)

from .models import AthleteLog


# ----------------------------------
# Home
# ----------------------------------
def home(request):
    return render(request, "home.html")


# ----------------------------------
# Register
# ----------------------------------
def register(request):

    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")

    else:
        form = RegisterForm()

    return render(request, "register.html", {"form": form})


# ----------------------------------
# Login
# ----------------------------------
def login_user(request):

    if request.method == "POST":

        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            return redirect("dashboard")

    else:
        form = AuthenticationForm()

    return render(request, "login.html", {"form": form})


# ----------------------------------
# Logout
# ----------------------------------
@login_required
def logout_user(request):

    logout(request)

    return redirect("home")


# ----------------------------------
# Dashboard
# ----------------------------------
@login_required
def dashboard(request):

    logs = AthleteLog.objects.filter(user=request.user).order_by("date")

    total_logs = logs.count()

    avg_sleep = logs.aggregate(Avg("sleep_hours"))["sleep_hours__avg"] or 0
    avg_sleep = round(float(avg_sleep), 1)

    avg_calories = logs.aggregate(Avg("calories"))["calories__avg"] or 0
    avg_calories = round(avg_calories, 1)

    avg_water = logs.aggregate(Avg("water"))["water__avg"] or 0
    avg_water = round(avg_water, 1)

    labels = []
    sleep = []
    weight = []

    for log in logs:
        labels.append(log.date.strftime("%d %b"))
        sleep.append(float(log.sleep_hours))
        weight.append(float(log.weight))

    # Workout streak
    streak = 0
    today = date.today()

    log_dates = set(log.date for log in logs)

    while today in log_dates:
        streak += 1
        today -= timedelta(days=1)

    # Today's log
    today_log = AthleteLog.objects.filter(
        user=request.user,
        date=date.today()
    ).first()

    if today_log:
        today_sleep = float(today_log.sleep_hours)
        today_calories = today_log.calories
        today_water = today_log.water
    else:
        today_sleep = 0
        today_calories = 0
        today_water = 0

    profile = request.user.profile

    context = {
        "logs": logs,
        "total_logs": total_logs,
        "avg_sleep": avg_sleep,
        "avg_calories": avg_calories,
        "avg_water": avg_water,
        "streak": streak,

        "labels": json.dumps(labels),
        "sleep": json.dumps(sleep),
        "weight": json.dumps(weight),

        "today_sleep": today_sleep,
        "today_calories": today_calories,
        "today_water": today_water,

        "sleep_goal": profile.sleep_goal,
        "calorie_goal": profile.calorie_goal,
        "water_goal": profile.water_goal,
    }

    return render(request, "dashboard.html", context)


# ----------------------------------
# Add Log
# ----------------------------------
@login_required
def add_log(request):

    if request.method == "POST":

        form = AthleteLogForm(request.POST)

        if form.is_valid():

            log = form.save(commit=False)
            log.user = request.user
            log.save()

            return redirect("dashboard")

        else:
            print(form.errors)

    else:

        form = AthleteLogForm()

    return render(request, "add_log.html", {"form": form})


# ----------------------------------
# Edit Log
# ----------------------------------
@login_required
def edit_log(request, id):

    log = AthleteLog.objects.get(
        id=id,
        user=request.user
    )

    if request.method == "POST":

        form = AthleteLogForm(
            request.POST,
            instance=log
        )

        if form.is_valid():

            form.save()

            return redirect("dashboard")

    else:

        form = AthleteLogForm(instance=log)

    return render(request, "add_log.html", {"form": form})


# ----------------------------------
# Delete Log
# ----------------------------------
@login_required
def delete_log(request, id):

    log = AthleteLog.objects.get(
        id=id,
        user=request.user
    )

    log.delete()

    return redirect("dashboard")


# ----------------------------------
# Profile
# ----------------------------------
@login_required
def profile(request):

    if request.method == "POST":

        u_form = UserUpdateForm(
            request.POST,
            instance=request.user
        )

        p_form = ProfileUpdateForm(
            request.POST,
            request.FILES,
            instance=request.user.profile
        )

        if u_form.is_valid() and p_form.is_valid():

            u_form.save()
            p_form.save()

            return redirect("profile")

    else:

        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=request.user.profile)

    return render(
        request,
        "profile.html",
        {
            "u_form": u_form,
            "p_form": p_form
        }
    )


# ----------------------------------
# BMI Calculator
# ----------------------------------
@login_required
def bmi_calculator(request):

    bmi = None
    category = None

    if request.method == "POST":

        height = float(request.POST["height"]) / 100
        weight = float(request.POST["weight"])

        bmi = round(weight / (height * height), 2)

        if bmi < 18.5:
            category = "Underweight"

        elif bmi < 25:
            category = "Normal Weight"

        elif bmi < 30:
            category = "Overweight"

        else:
            category = "Obese"

    return render(
        request,
        "bmi.html",
        {
            "bmi": bmi,
            "category": category,
        },
    )


# ----------------------------------
# Download PDF Report
# ----------------------------------
@login_required
def download_report(request):

    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = 'attachment; filename="Fitness_Report.pdf"'

    doc = SimpleDocTemplate(response)
    elements = []

    data = [[
        "Date",
        "Sleep (hrs)",
        "Weight (kg)",
        "Calories",
        "Water (L)",
        "Food Intake",
        "Workout"
    ]]

    logs = AthleteLog.objects.filter(
        user=request.user
    ).order_by("-date")

    for log in logs:

        data.append([
            str(log.date),
            str(log.sleep_hours),
            str(log.weight),
            str(log.calories),
            str(log.water),
            log.food_intake,
            log.workout_plan,
        ])

    table = Table(data)

    table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#ff3b5c")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("BOTTOMPADDING", (0, 0), (-1, 0), 12),
    ("BACKGROUND", (0, 1), (-1, -1), colors.beige),
    ("GRID", (0, 0), (-1, -1), 1, colors.black),
    ("ALIGN", (0, 0), (-1, -1), "CENTER"),
]))

    elements.append(table)

    doc.build(elements)

    return response
# ----------------------------------
# Workout Calendar
# ----------------------------------
@login_required
def workout_calendar(request):

    today = datetime.today()

    cal = calendar.monthcalendar(today.year, today.month)

    workout_days = AthleteLog.objects.filter(
        user=request.user,
        date__year=today.year,
        date__month=today.month
    ).values_list("date", flat=True)

    workout_days = [d.day for d in workout_days]

    context = {
        "calendar": cal,
        "month": today.strftime("%B"),
        "year": today.year,
        "workout_days": workout_days,
    }

    return render(request, "calendar.html", context)