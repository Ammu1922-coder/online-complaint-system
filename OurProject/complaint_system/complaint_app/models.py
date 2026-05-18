from django.db import models
from django.contrib.auth.models import User

CATEGORY_CHOICES = [
    ('General', 'General'),
    ('Technical', 'Technical'),
    ('Service', 'Service'),
    ('Billing', 'Billing'),
    ('Other', 'Other'),
]

STATUS_CHOICES = [
    ('Pending', 'Pending'),
    ('In Progress', 'In Progress'),
    ('Resolved', 'Resolved'),
]


class Complaint(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='General')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)
    resolved_notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.title} - {self.status}"
