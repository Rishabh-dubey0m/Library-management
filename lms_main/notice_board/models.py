from django.db import models

# Create your models here.

class Notice(models.Model):
    title = models.CharField(max_length=100)
    details = models.CharField(max_length=2909)
    
    
    
    def __str__(self):
        return self.title