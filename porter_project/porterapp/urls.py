
from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    # path('driver/register/', views.driver_register, name='driver_register'),
]


