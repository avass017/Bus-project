from django.contrib import admin

from bus_app import models


from bus_app.models import Owner, Passenger, Bus, Trip

# Register your models here.
admin.site.register(models.Login)
admin.site.register(Owner)
admin.site.register(Passenger)
admin.site.register(Bus)
admin.site.register(Trip)


