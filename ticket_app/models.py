from django.db import models
from user_app.models import User
# Create your models here.
class Ticket(models.Model):
    STATUS_CHOICES = (
        ('OPEN','Open'),
        ('IN_PROGRESS', 'In_Progress'),
        ('RESOLVED','Resolved'),
        ('CLOSED', 'Closed'),
    )
    URGENCY_CHOICES = (
        ('LOW', 'Low'),
        ('MEDIUM', 'Medium'),
        ('HIGH', 'High'),
    )
    title = models.CharField(max_length=100)
    description = models.TextField()
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name= 'created_tickets' )
    assigned_to = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='assigned_tickets')
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='OPEN')
    priority = models.CharField(max_length=14, choices=URGENCY_CHOICES, default='LOW')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class Comment(models.Model):
    ticket = models.ForeignKey(Ticket, on_delete=models.CASCADE, related_name='comments'  )
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)



















