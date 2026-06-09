from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('post/<int:post_id>/', views.post_detail, name='post_detail'),
    path('category/<str:category_name>/', views.category_posts, name='category_posts'),
    path('create/', views.create_post, name='create_post'),
]
