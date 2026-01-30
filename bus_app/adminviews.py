from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from bus_app.forms import OwnerRegister, PassengerRegister, TripRegister
from bus_app.models import Owner, Passenger, Bus, Trip

@login_required(login_url='login_view')
def owner_view(request):
    data = Owner.objects.all()
    return render(request, 'admin/owr_list.html', {"data":data})
@login_required(login_url='login_view')
def pass_view(request):
    data = Passenger.objects.all()
    return render(request, 'admin/pass_list.html', {"data":data})
@login_required(login_url='login_view')
def trip_view(request):
    data = Trip.objects.all()
    return render(request, 'admin/trip_list.html', {"data":data})
@login_required(login_url='login_view')
def bus_view(request):
    data = Bus.objects.all()
    return render(request, 'admin/bus_dash.html', {"data":data})

@login_required(login_url='login_view')
def owner_update(request,id):
    owr_up=Owner.objects.get(id=id)

    if request.method == "POST":
        up_form = OwnerRegister(request.POST,instance=owr_up)
        if up_form.is_valid():
            up_form.save()
            return redirect('owner_view')
    else:
        up_form = OwnerRegister(instance=owr_up)
    return render(request,'admin/owr_update.html',{'data':up_form})

@login_required(login_url='login_view')
def pass_update(request,id):
    pas_up=Passenger.objects.get(id=id)

    if request.method == "POST":
        up_form = PassengerRegister(request.POST,instance=pas_up)
        if up_form.is_valid():
            up_form.save()
            return redirect('pass_view')
    else:
        up_form = PassengerRegister(instance=pas_up)
    return render(request,'admin/pass_update.html',{'data':up_form})
@login_required(login_url='login_view')
def owner_delete(request,id):
    owr_del=Owner.objects.get(id=id)
    owr_del.delete()
    return redirect('owner_view')
@login_required(login_url='login_view')
def pass_delete(request,id):
    pas_del=Passenger.objects.get(id=id)
    pas_del.delete()
    return redirect('pass_view')
@login_required(login_url='login_view')
def trip_remove(request, id):
    trip_remove = Trip.objects.get(id=id)
    trip_remove.delete()
    return redirect('trip_list')
@login_required(login_url='login_view')
def trip_add(request):
    if request.method == "POST":
        trip_form = TripRegister(request.POST)
        if trip_form.is_valid():
            trip_form.save()
            return redirect('trip_view')
    else:
        trip_form = TripRegister()

    return render(request, "admin/trip_add.html", {"trip_form": trip_form})

