from django.db import models


class Task(models.Model):
    STATUS = [("pending", "Pending"), ("in_progress", "In progress"), ("completed", "Completed")]
    PRIORITY = [("low", "Low"), ("medium", "Medium"), ("high", "High")]
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS, default="pending")
    priority = models.CharField(max_length=10, choices=PRIORITY, default="medium")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at", "-id"]

    def __str__(self):
        return self.title
