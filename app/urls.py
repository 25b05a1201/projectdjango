from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('colleges/', views.colleges, name='colleges'),
    path('students/', views.students, name='students'),
    path('address/', views.address, name='address'),
       path('signup/', views.signup, name='signup'),
    path('email/', views.email_form, name='email'),
    path('login/', views.login_view, name='login'),
    
]

