from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('shorten/', views.shorten_url, name='shorten_url'),
    path('stats/<str:short_code>/', views.stats, name='stats'),
    path('all/', views.all_urls, name='all_urls'),
    path('<str:short_code>/', views.redirect_url, name='redirect_url'),
]