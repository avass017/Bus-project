from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.core.checks import messages
from django.shortcuts import redirect, render

from bus_app.forms import PassengerRegister, BookingRegister
from bus_app.models import Passenger, Bus, Trip, Cart, Tripbook

@login_required(login_url='login_view')
def pas_edit(request):

    user=request.user
    passenger=Passenger.objects.get(Passenger_detail=user)

    if request.method == "POST":
        pas_form = PassengerRegister(request.POST,request.FILES,instance=passenger)
        if pas_form.is_valid():
            pas_form.save()
            return redirect('passenger_profile')
    else:
        pas_form = PassengerRegister(instance=passenger)
    return render(request,"passenger/ps_updt.html",{"data":pas_form})
@login_required(login_url='login_view')
def passbus_list(request):
    data=Bus.objects.all()
    return render(request,'passenger/passbus_list.html',{'data':data})
@login_required(login_url='login_view')
def trips_list(request):
    data=Trip.objects.filter(status=1)
    return render(request,'passenger/trips_list.html',{'data':data})
    return render(request,'passenger/trips_list.html',{'data':data})

@login_required(login_url='login_view')
def bus_trip_view(request, id):
    # bus = Bus.objects.get(id=id)
    passenger=Passenger.objects.get(Passenger_detail=request.user)
    trips = Trip.objects.filter(trip_details=id)

    return render(request, 'passenger/trips_list.html', {'data': trips})
@login_required(login_url='login_view')
def add_to_cart(request, id):

    passenger = Passenger.objects.get(Passenger_detail=request.user)

    trip = Trip.objects.get(id=id)

    Cart.objects.create( passenger=passenger, trip_details=trip )
    return redirect('cart_view')
@login_required(login_url='login_view')
def cart_view(request):
    passenger = Passenger.objects.get(Passenger_detail=request.user)

    data = Cart.objects.filter(passenger=passenger)


    return render(request, 'passenger/cart_list.html', {'data': data})
@login_required(login_url='login_view')
def cart_remove(request,id):
    cart_re=Cart.objects.get(id=id)
    cart_re.delete()
    return redirect('cart_view')
@login_required(login_url='login_view')
def book_now(request, id):
    passenger = Passenger.objects.get(Passenger_detail=request.user)
    trip = Trip.objects.get(id=id)
    Tripbook.objects.create(passenger=passenger,trip_details=trip)

    return redirect('my_tickets')
@login_required(login_url='login_view')
def my_tickets(request):
    passenger = Passenger.objects.get(Passenger_detail=request.user)
    data =Tripbook.objects.filter(passenger=passenger)

    return render(request, 'passenger/booknow.html', {'data': data})
@login_required(login_url='login_view')
def ticket_cancel(request,id):
    ticket_re=Tripbook.objects.get(id=id)
    ticket_re.delete()
    return redirect('my_tickets')

@login_required(login_url='login_view')
def book_now(request, id):

    passenger = Passenger.objects.get(Passenger_detail=request.user)
    trip = Trip.objects.get(id=id) #id get
    availabile_seat = trip.seat_count

    if request.method == "POST":
        form = BookingRegister(request.POST) # numer

        if form.is_valid():
            passenger_count = form.cleaned_data['ticket']
            print(passenger_count)

        if availabile_seat >= passenger_count:

            booking = form.save(commit=False)
            booking.passenger=passenger
            booking.trip_details = trip
            booking.save()


# to reduce seat count

            availabile_seat = availabile_seat - passenger_count
            trip.seat_count = availabile_seat
            trip.save()
            return redirect('my_tickets')
        else:
            messages.info(request, "Booking not Available.")









    else:
        form = BookingRegister()

    return render(request, 'passenger/booking.html', {'form': form, 'trip': trip})

def Log_out(request):
    logout(request)
    return redirect('bus')