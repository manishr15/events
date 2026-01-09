from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('events/', views.event_list, name='events'),

    path('login/', views.student_login, name='login'),
    path('logout/', views.student_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('student-register/', views.student_register, name='student_register'),

    path('register/<int:event_id>/', views.register_event, name='register_event'),
    
]
