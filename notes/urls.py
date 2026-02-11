from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('create/', views.create, name='create'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
]