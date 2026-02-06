from django.urls import path
from .views import home, check_button

urlpatterns = [
    path('', home, name='home'),
    path('check/', check_button, name='check'),
]
