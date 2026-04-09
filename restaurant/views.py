from rest_framework import generics
from .models import Booking
from .serializers import BookingSerializer
from django.shortcuts import render
from .forms import BookingForm

# API view
class BookingView(generics.ListCreateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

# Template view
def booking(request):
    form = BookingForm()
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
    return render(request, 'booking.html', {'form': form})