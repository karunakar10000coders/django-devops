import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'djangodemo.settings')
django.setup()

from api.models import Product, User, Post

if not Product.objects.exists():
    Product.objects.create(name="MacBook Pro 14", price=1999.99, category="Electronics")
    Product.objects.create(name="Noise Canceling Headphones", price=299.00, category="Audio")
    Product.objects.create(name="Standing Desk", price=450.50, category="Furniture")
    print("Seeded Products")

if not User.objects.exists():
    User.objects.create(name="Alice Smith", email="alice@example.com", role="ADMIN")
    User.objects.create(name="Bob Jones", email="bob@example.com", role="USER")
    User.objects.create(name="Charlie Davis", email="charlie@example.com", role="USER")
    print("Seeded Users")

if not Post.objects.exists():
    Post.objects.create(title="Welcome to Django REST API", content="Django REST Framework simplifies API creation with Python.", author_id=1)
    Post.objects.create(title="Python 3.11 Features", content="Performance improvements in Python 3.11 are impressive.", author_id=2)
    Post.objects.create(title="Building UI with Django", content="Combining Django templates with async fetch API gives smooth SPA feel.", author_id=1)
    print("Seeded Posts")
