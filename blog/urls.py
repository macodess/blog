# blog\urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('contacts/', views.contacts, name='contacts'),
    path('post/<int:id>/', views.post_detail, name='post_detail'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
    path(
        'profile/password/',
        views.PasswordChangeView.as_view(),
        name='password_change'
    ),

      # Páginas do menu Sobre
    path('sobre-site/', views.sobre_site, name='sobre_site'),
    path('sobre-autor/', views.sobre_autor, name='sobre_autor'),
    path('privacidade/', views.privacidade, name='privacidade'),
]
