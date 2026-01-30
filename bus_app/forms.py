from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from bus_app.models import Login, Owner, Passenger, Bus, Trip, Cart, Tripbook


class LoginRegister(UserCreationForm):
    username = forms.CharField()
    password1 = forms.CharField(label="password" , widget=forms.PasswordInput)
    password2 = forms.CharField(label="confirm password", widget=forms.PasswordInput)

    class Meta:
        model = Login
        fields = ('username', 'password1', 'password2')
        # __all__ = exclude = ('user',)

class OwnerRegister(forms.ModelForm):

    class Meta:
        model = Owner
        fields = ('name', 'bus_no', 'email','phone','document')

class PassengerRegister(forms.ModelForm):

     class Meta:
        model = Passenger
        fields = ('name', 'email','phone','address','document')

class BusRegister(forms.ModelForm):
    class Meta:
        model = Bus
        fields = ('name','bus_no','specification','Air_Conditioning','root','document')

class TripRegister(forms.ModelForm):
    class Meta:
        model = Trip
        fields = ('trip_details','date','departure_time','arrival_time','charge','route','seat_count')
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'departure_time': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'arrival_time': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
        }

class BookingRegister(forms.ModelForm):
    class Meta:
        model = Tripbook
        fields = ('ticket',)

