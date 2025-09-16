from django.urls import path
from .views import BlogPostListCreate, BlogPostDetail
from rest_framework.routers import DefaultRouter


urlpatterns = [
    path('posts/', BlogPostListCreate.as_view(), name='blogpost-list'),
    path('posts/<int:pk>/', BlogPostDetail.as_view(), name='blogpost-detail'),
]
