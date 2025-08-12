from django.shortcuts import render
from .models import Car

def public_car_list(request):
    city = request.GET.get('city')
    mark = request.GET.get('mark')

    cars = Car.objects.all()
    if city:
        cars = cars.filter(location=city)
    if mark:
        cars = cars.filter(mark=mark)

    cities = Car.objects.values_list('location', flat=True).distinct()
    marks = Car.objects.values_list('mark', flat=True).distinct()

    return render(request, 'core/public_car_list.html', {
        'cars': cars,
        'cities': cities,
        'marks': marks,
    })
# Create your views here.

