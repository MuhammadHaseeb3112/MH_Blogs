from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('category/<int:category_id>/', views.post_by_category, name='post_by_category'),
    path('createblog/', views.create_blog, name='createblog'),
    path('viewblog/', views.view_blog, name='viewblog'),
    path('blogs/<slug:slug>/', views.blogs, name = 'blogs'),
    path('search/' , views.search, name='search'),
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('logout/', views.logout, name='logout'),

]