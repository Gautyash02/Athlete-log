from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    image = models.ImageField(
        upload_to="profile_pics",
        default="default.png"
    )

    # Daily Goals
    calorie_goal = models.IntegerField(default=2200)

    water_goal = models.FloatField(default=3)

    sleep_goal = models.FloatField(default=8)

    def __str__(self):
        return self.user.username


class AthleteLog(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    date = models.DateField(auto_now_add=True)

    sleep_hours = models.DecimalField(
        max_digits=4,
        decimal_places=1
    )

    weight = models.FloatField(default=60)

    calories = models.IntegerField(default=0)

    water = models.FloatField(default=0)

    food_intake = models.TextField()

    workout_plan = models.TextField()

    def __str__(self):
        return f"{self.user.username} - {self.date}"
