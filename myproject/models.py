from django.db import models

# Create your models here.

class books(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField(max_length=512)
    body = models.TextField()
    pages = models.IntegerField(default=3)
    prices = models.DecimalField(max_digits=8, decimal_places=2)
    author = models.CharField(max_length=60)
    
    
    def __str__(self):
        return super.title