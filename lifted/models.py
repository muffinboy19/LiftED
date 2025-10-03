from django.db import models
from django.contrib.auth.models import User
# Create your models here

class Campaign(models.Model):
    STATUS_CHOICES = (
        {'draft':'Draft'},
        {'activate':'Activate'},
        {'successfull':'Sucessful'},
        {'failed':'Failed'},
        {'cancelled':'Cancelled'},
    )
    
    creator = models.ForeignKey(User,on_delete=models.CASCADE,related_name='campaigns')
    
    
    title  = models.CharField(max_length=200)
    
    description = models.TextField() # this does not have any  limit to it 
    
    goal = models.DecimalField(max_digits=10,decimal_places=2,default=0.00)
    
    pledged_amount = models.DecimalField(max_digits=10,decimal_places=2,default=0.00)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    end_date = models.DateTimeField()
    #this one sets manually as th is is soomt hithat nedd to be set upa mahual y
    
    