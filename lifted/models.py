# lifted/models.py

from django.db import models
from django.conf import settings

# --- MODEL 1: Campaign ---
class Campaign(models.Model):
    class Status(models.TextChoices):
        DRAFT = 'DRAFT', 'Draft'
        ACTIVE = 'ACTIVE', 'Active'
        SUCCESSFUL = 'SUCCESSFUL', 'Successful'
        FAILED = 'FAILED', 'Failed'
        CANCELLED = 'CANCELLED', 'Cancelled'
    
    creator = models.ForeignKey(
        settings.AUTH_USER_MODEL, # Correctly refers to your user model
        on_delete=models.CASCADE,
        related_name='campaigns'
    )
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    goal = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    pledged_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    created_at = models.DateTimeField(auto_now_add=True)
    end_date = models.DateTimeField()
    
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.DRAFT
    )
    
    def __str__(self):
        return self.title

# --- MODEL 2: Pledge ---
# MOVED: Pledge is now a separate, top-level class.
class Pledge(models.Model):
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        COMPLETED = 'COMPLETED', 'Completed'
        FAILED = 'FAILED', 'Failed'
    
    backer = models.ForeignKey(
        settings.AUTH_USER_MODEL, # FIX: Corrected typo from AUTH to AUTH_USER_MODEL
        on_delete=models.CASCADE,
        related_name='pledges'
    )
    campaign = models.ForeignKey(
        Campaign,
        on_delete=models.CASCADE,
        related_name='pledges'
    )
    
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )
    
    def __str__(self):
        return f"{self.backer} pledged {self.amount} to {self.campaign.title}"