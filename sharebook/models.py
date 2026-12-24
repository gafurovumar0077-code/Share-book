from django.db import models
from accounts.models import *
# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=50)
    def __str__(self):
        return self.name



class Book(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    author = models.CharField(max_length=120)
    year = models.CharField(max_length=30)
    price = models.PositiveIntegerField(default=0)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    is_available = models.BooleanField(default=True)
    create_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.title



class Share(models.Model):
    TYPE = [("available", "Available"), ("unavailable", "Unavailable")]
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=120, choices=TYPE, default="available")
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.user