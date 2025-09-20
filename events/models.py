from django.db import models
import datetime
# Create your models here.
class Eves(models.Model):
    userId = models.CharField(max_length=50, null=False)
    source = models.CharField(max_length=50, blank=True, null = True)
    event_type = models.CharField(max_length=50, blank=True, null=True)
    payload = models.JSONField(null=True, blank=True)
    normalized_value = models.CharField(max_length=100, null=True, blank=True)
    # issue likely in timestamp 
    # timestamp = datetime.date
    timestamp = models.DateTimeField(auto_now_add=True,null=True, blank=True) 

