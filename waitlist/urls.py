from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  
    path('confirmation-sent/', views.confirmation_sent, name='confirmation_sent'),  
    path('accounts/confirm-email/<str:token>/', views.confirm_email, name='confirm_email'),  
]

