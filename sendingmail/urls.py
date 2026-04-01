from django.urls import path
from . import views

urlpatterns = [
    path('', views.send_email, name='home'),
    path('send_email/', views.send_email, name='send_email'),
    path('send_otp/', views.send_otp, name='send_otp'),
    path('validate_otp/', views.validate_otp, name='validate_otp'),
]