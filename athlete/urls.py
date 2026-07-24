from django.urls import path
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),

    # Authentication
    path('register/', views.register, name='register'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),

    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),

    # Daily Logs
    path('add-log/', views.add_log, name='add_log'),
    path('edit-log/<int:id>/', views.edit_log, name='edit_log'),
    path('delete-log/<int:id>/', views.delete_log, name='delete_log'),

    # Profile
    path('profile/', views.profile, name='profile'),

    # BMI Calculator
    path('bmi/', views.bmi_calculator, name='bmi'),

    # PDF Report
    path('report/', views.download_report, name='download_report'),

    # Workout Calendar
   path('calendar/', views.workout_calendar, name='calendar'),
]