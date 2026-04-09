from django.urls import path
from .views import BookingView, booking

urlpatterns = [
    path('booking/', BookingView.as_view(), name='booking-api'),
    path('book/', booking, name='booking'),
]