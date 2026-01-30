from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models import Model


# Create your models here.


class Login(AbstractUser):
    is_passenger = models.BooleanField(default=False)
    is_owner = models.BooleanField(default=False)




class Passenger(models.Model):
    Passenger_detail = models.OneToOneField("Login",on_delete=models.DO_NOTHING)
    name = models.CharField(max_length=50)
    email = models.EmailField(max_length=50)
    phone = models.CharField(max_length=10)
    address = models.TextField()
    document = models.FileField(upload_to='documents/')

    def __str__(self):
        return self.name

class Owner(models.Model):
    owner_details = models.OneToOneField("Login", on_delete=models.DO_NOTHING)
    name = models.CharField(max_length=100)
    bus_no = models.CharField()
    email = models.EmailField()
    phone = models.CharField(max_length=11)
    document = models.FileField(upload_to='documents/')



class Bus(models.Model):

    bus_detail =models.ForeignKey("Owner",on_delete=models.DO_NOTHING)
    name = models.CharField(max_length=100)
    bus_no = models.CharField()


    specific = (
        ("SLEEPER", "sleeper"),
        ("SEATER", "seater"),
        ("Mini Bus", "mini Bus"),
        ("Luxury Bus", "luxury Bus"),

    )

    specification = models.CharField(max_length=100,
                      choices=specific,
                      default="SLEEPER")


    ac = (

        ("AC", "AC"),
        ("NON_AC", "non_AC"),


    )

    Air_Conditioning = models.CharField(max_length=100,
                      choices=ac,
                      default="AC")

    bus_root = (
        ("KOCHI-KOZHIKODE", "kochi-kochikode"),
        ("MUMBAI-DELHI", "mumbai-delhi"),
        ("KASARKODE-TRIVANDRAM","kasarkode-trivandram"),
        ("KARNATAKA-KOCHI", "karnataka-kochi"),
        ("KOZHIKODE-BANGLORE", "kozhikode-banglore"),


    )

    root = models.CharField(max_length=100,choices=bus_root,default="kochi-kochikode")

    document = models.FileField(upload_to='documents/')

    def __str__(self):
        return self.bus_no




class Trip(models.Model):
        trip_details = models.ForeignKey("Bus", on_delete=models.DO_NOTHING)
        date = models.DateField()
        departure_time = models.TimeField()
        arrival_time = models.TimeField()
        charge = models.DecimalField(max_digits=8, decimal_places=2)
        bus_route = (
            ("KOCHI  KOZHIKODE", "kochi-kozhikode"),
            ("MUMBAI-DELHI", "mumbai-delhi"),
            ("KASARKODE-THIRUVANANTHAPURAM", "kasarkode-thiruvananthapuram"),
            ("KARNATAKA-KOCHI", "karnataka-kochi"),
            ("KOZHIKODE-BANGLORE", "kozhikode-banglore"),
            ("KOZHIKODE-PALAKKAD", "kozhikode-palakkad"),

        )

        route = models.CharField(max_length=100,
                                 choices=bus_route,
                                 default="kochi-kozhikode")

        seat_count =models.PositiveIntegerField(default=48)
        status = models.BooleanField(default=0)


class Cart(models.Model):
    trip_details = models.ForeignKey("Trip",on_delete=models.DO_NOTHING)
    passenger = models.ForeignKey("Passenger",on_delete=models.DO_NOTHING)
    status = models.BooleanField(default=0)


class Tripbook(models.Model):
    trip_details = models.ForeignKey("Trip",on_delete=models.DO_NOTHING)
    passenger = models.ForeignKey("Passenger",on_delete=models.DO_NOTHING)
    ticket = models.IntegerField(default=1)

