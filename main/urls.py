from django.urls import path
from . import views

app_name = 'main'
urlpatterns = [
    path('',  views.home , name = 'home'),
    path('about/',views.about, name = 'about'),
    path('contacts', views.contacts , name = 'contacts'),
    path('projects', views.projects , name = 'projects'),
    path('experiences', views.experience, name='experience'),
    
]