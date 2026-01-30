from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import render, redirect


from bus_app.forms import OwnerRegister, LoginRegister, PassengerRegister
from bus_app.models import Login, Owner, Passenger, Bus


# Create your views here.

def bus(request):
    return render(request,'indexcopy.html')

def dash(request):
    return render(request,'dashbord.html')

def log(request):
    return render(request,'log.html')
@login_required(login_url='login_view')
def admin2(request):
    return render(request,'admin/adminbase.html')
@login_required(login_url='login_view')

def owner(request):
    return render(request,'owner/owner.html')
@login_required(login_url='login_view')

def passenger(request):
    return render(request,'passenger/passenger.html')





def owr_add(request):

    if request.method == "POST":
        owr_form = OwnerRegister(request.POST,request.FILES)
        login_form = LoginRegister(request.POST)

        if owr_form.is_valid() and login_form.is_valid():
            owr = login_form.save(commit=False)
            owr.is_owner = True
            owr.save()

            user = owr_form.save(commit=False)
            user. owner_details  = owr
            user.save()


    else:
            owr_form = OwnerRegister()
            login_form = LoginRegister()


    return render(request,'reg.html',{'owr_form':owr_form,'login_form':login_form})



def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            if user.is_staff:
                return redirect('admin2')

            elif user.is_owner:
                return redirect('owner')

            elif user.is_passenger:
                return redirect('passenger')

        else:
            messages.info(request, 'invalid')
    return render(request, 'log.html')


def sign_register(request):
    prod_up=sign_register
    if request.method == 'POST':
        up_form = OwnerRegister(request.POST,instance=prod_up)
        if up_form.is_valid():
            up_form.save()
            return redirect('login_view')
    else:
        up_form = OwnerRegister(instance=prod_up)
    return render(request,'register.html',{'data':up_form})



def ps_add(request):

    if request.method == "POST":
        ps_form = PassengerRegister(request.POST, request.FILES)
        login_form = LoginRegister(request.POST)

        if ps_form.is_valid() and login_form.is_valid():
            login = login_form.save(commit=False)
            login.is_passenger = True
            login.save()

            passenger = ps_form.save(commit=False)
            passenger.Passenger_detail = login
            passenger.save()

    else:
        ps_form = PassengerRegister()
        login_form = LoginRegister()

    return render(request, "passreg.html", {'ps_form':ps_form,'login_form':login_form})

def ps_register(request):
    prod_up=ps_register
    if request.method == 'POST':
        up_form = PassengerRegister(request.POST, instance=prod_up)
        if up_form.is_valid():
            up_form.save()
            return redirect('login_view')
    else:
        up_form = PassengerRegister(instance=prod_up)
    return render(request, "passreg.html", {"data":up_form})



@login_required(login_url='login_view')
def passenger_profile(request):
    data = request.user
    # print(data.id)
    passenger_profile = Passenger.objects.get(Passenger_detail=data.id)
    # print(passenger_profile.phone)
    return render(request,"passenger/passenger_profile.html",{"data":passenger_profile})

@login_required(login_url='login_view')
def owner_profile(request):
    data = request.user
    owner_profile = Owner.objects.get(owner_details=data.id)

    return render(request,"owner/owner_profile.html",{"data":owner_profile})

@login_required(login_url='login_view')
def bus_available(request):
    data=Bus.objects.all()
    return render(request,'bus_available.html',{'data':data})
