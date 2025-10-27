from django.db import models
from django.contrib.auth.models import User

class Cooperative(models.Model):
    name = models.CharField(max_length=200, unique=True)
    address = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Member(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    cooperative = models.ForeignKey(Cooperative, related_name='members', on_delete=models.CASCADE)
    pseudonyme = models.CharField(max_length=100)
    phone = models.CharField(max_length=30, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.pseudonyme} ({self.cooperative.name})"

class Product(models.Model):
    cooperative = models.ForeignKey(Cooperative, related_name='products', on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

class Production(models.Model):
    product = models.ForeignKey(Product, related_name='productions', on_delete=models.CASCADE)
    quantity = models.FloatField()
    harvest_date = models.DateField()
    notes = models.TextField(blank=True)

class Order(models.Model):
    product = models.ForeignKey(Product, related_name='orders', on_delete=models.SET_NULL, null=True)
    buyer_name = models.CharField(max_length=255)
    quantity = models.IntegerField()
    total = models.DecimalField(max_digits=10, decimal_places=2)
    paid = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

class Training(models.Model):
    cooperative = models.ForeignKey(Cooperative, related_name='trainings', on_delete=models.CASCADE)
    title = models.CharField(max_length=250)
    description = models.TextField()
    video_url = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
