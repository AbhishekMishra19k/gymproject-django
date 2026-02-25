from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home),
    path('header/', views.header),
    path('footer/', views.footer),
    path('feature/', views.feature),
    path('membership/', views.membership),
    path('testimonial/', views.testimonial),
    path('contact/', views.contact),
]