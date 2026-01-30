from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from bus_app.forms import OwnerRegister, BusRegister
from bus_app.models import Owner, Bus, Trip

@login_required(login_url='login_view')
def owr_edit(request):

    user=request.user
    owr=Owner.objects.get(owner_details=user)

    if request.method == "POST":
        owr_form = OwnerRegister(request.POST,request.FILES,instance=owr)
        if owr_form.is_valid():
            owr_form.save()
            return redirect('owner_profile')
    else:
        owr_form = OwnerRegister(instance=owr)
    return render(request,"owner/owr_edit.html",{"data":owr_form})

@login_required(login_url='login_view')
def bus_add(request):
    if request.method == "POST":
        bus_form = BusRegister(request.POST, request.FILES)
        if bus_form.is_valid():
            bus = bus_form.save(commit=False)
            owner = Owner.objects.get(owner_details=request.user)
            bus.bus_detail = owner
            bus.save()
            return redirect('owner_profile')
    else:
        bus_form = BusRegister()

    return render(request, 'owner/bus.html', {'bus_form': bus_form})
@login_required(login_url='login_view')
def bus_list(request):
    owner = Owner.objects.get(owner_details=request.user)
    data = Bus.objects.filter(bus_detail=owner)
    return render(request, 'owner/bus_list.html', {'data': data})
@login_required(login_url='login_view')
def bus_update(request,id):
    bus_up=Bus.objects.get(id=id)

    if request.method == "POST":
        up_form = BusRegister(request.POST,instance=bus_up)
        if up_form.is_valid():
            up_form.save()
            return redirect('bus_list')
    else:
        up_form = BusRegister(instance=bus_up)
    return render(request,'owner/bus_update.html',{'data':up_form})
@login_required(login_url='login_view')
def bus_delete(request,id):
    bus_del=Bus.objects.get(id=id)
    bus_del.delete()
    return redirect('bus_list')


@login_required(login_url='login_view')
def tripo_list(request):
    data=Trip.objects.all()
    return render(request,'owner/tripo_list.html',{'data':data})

def Log_out(request):
    logout(request)
    return redirect('bus')

@login_required(login_url='login_view')
def accept(request, id):
    trip = Trip.objects.get(id=id)
    trip.status = 1
    trip.save()

    return redirect('tripo_list')
