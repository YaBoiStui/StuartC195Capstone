from django.db import models
from django.contrib.auth.models import User


class RaceResult(models.Model):
    """
    Represents a race result entry.

    Attributes:
        race_name (CharField): Name of the race (max 100 chars).
        date (DateField): Date when the race took place.
        position (PositiveIntegerField): Position achieved in the race.
        car_used (CharField): Car used in the race (max 50 chars).
        notes (TextField): Optional notes about the race.
    """
    race_name = models.CharField(max_length=100)
    date = models.DateField()
    position = models.PositiveIntegerField()
    car_used = models.CharField(max_length=50)
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        """Return a human-readable string representation of the race result."""
        return f"{self.race_name} ({self.date})"


class Comment(models.Model):
    """
    Stores comments linked to a race result.

    Attributes:
        user (ForeignKey): The user who wrote the comment.
        race_result (ForeignKey): The race result being commented on.
        comment_text (TextField): The text of the comment.
        timestamp (DateTimeField): The date/time when the comment was created.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    race_result = models.ForeignKey(RaceResult, on_delete=models.CASCADE,
                                    related_name="comments")
    comment_text = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Return a human-readable string representation of the comment."""
        return f"{self.user.username} on {self.race_result.race_name}"


class Event(models.Model):
    """
    Stores event details.

    Attributes:
        name (CharField): Name of the event (max 200 chars).
        date (DateField): Date of the event.
        location (CharField): Optional location for the event.
        description (TextField): Optional description of the event.
    """
    name = models.CharField(max_length=200)
    date = models.DateField()
    location = models.CharField(max_length=200, blank=True)
    description = models.TextField(blank=True)

    def __str__(self):
        """Return a human-readable string representation of the event."""
        return f"{self.name} ({self.date})"
