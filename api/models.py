from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class User(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=50, default="USER")

    def __str__(self):
        return f"{self.name} ({self.email})"

class Post(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    author_id = models.IntegerField()

    def __str__(self):
        return self.title
