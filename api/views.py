from rest_framework import viewsets
from django.shortcuts import render
from .models import Product, User, Post
from .serializers import ProductSerializer, UserSerializer, PostSerializer

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all().order_by('id')
    serializer_class = ProductSerializer

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all().order_by('id')
    serializer_class = UserSerializer

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all().order_by('id')
    serializer_class = PostSerializer

def dashboard_view(request):
    return render(request, 'index.html')
