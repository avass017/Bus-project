from django.urls import path

from bus_app import views, adminviews, passengerviews, ownerviews
from bus_app.ownerviews import bus_update
from bus_app.views import passenger_profile

urlpatterns = [
 path("",views.bus,name="bus"),
 path("dash",views.dash,name="dash"),
 path("add", views.bus, name="add"),
 path("log", views.log, name="log"),
 path("owr_add", views.owr_add, name="owr_add"),
 path("admin2",views.admin2, name="admin2"),
 path("login_view",views.login_view,name="login_view"),
 path("owner", views.owner, name="owner"),
 path("passenger", views.passenger, name="passenger"),
 path("ps_add", views.ps_add, name="ps_add"),
 path("owner_view",adminviews.owner_view,name="owner_view"),
 path("pass_view", adminviews.pass_view, name="pass_view"),
 path("bus_view",adminviews.bus_view,name="bus_view"),
 path('update/<int:id>',adminviews.owner_update,name="owner_update"),
 path('pass_update/<int:id>',adminviews.pass_update, name="pass_update"),
 path('delete/<int:id>',adminviews.owner_delete,name="owner_delete"),
 path('pass_delete/<int:id>', adminviews.pass_delete, name="pass_delete"),
 path('bus_available', views.bus_available, name="bus_available"),
 path("passenger_profile", views.passenger_profile, name="passenger_profile"),
 path("owner_profile",views.owner_profile,name="owner_profile"),
 path("pas_edit", passengerviews.pas_edit, name="pas_edit"),
 path("owr_edit",ownerviews.owr_edit, name="owr_edit"),
 path("bus_add",ownerviews.bus_add,name="bus_add"),
 path("bus_list",ownerviews.bus_list,name="bus_list"),
 path("bus_update/<int:id>",ownerviews.bus_update,name="bus_update"),
 path("bus_delete/<int:id>",ownerviews.bus_delete,name="bus_delete"),
 path("passbus_list",passengerviews.passbus_list,name="passbus_list"),
 path("trip_add",adminviews.trip_add,name="trip_add"),
 path("trip_view",adminviews.trip_view,name="trip_view"),
 path('trips_list',passengerviews.trips_list,name="trips_list"),
 path('tripo_list',ownerviews.tripo_list,name="tripo_list"),
 path('bus_trip_view/<int:id>',passengerviews.bus_trip_view,name="bus_trip_view"),
 path('add_to_cart/<int:id>',passengerviews.add_to_cart, name="add_to_cart"),
 path('cart_view',passengerviews.cart_view,name="cart_view"),
 path('cart_remove/<int:id>',passengerviews.cart_remove,name="cart_remove"),
 path('book_now/<int:id>',passengerviews.book_now,name="book_now"),
 path('my_tickets',passengerviews.my_tickets,name="my_tickets"),
 path('ticket_cancel/<int:id>',passengerviews.ticket_cancel,name="ticket_cancel"),
 path('Log_out',passengerviews.Log_out,name="Log_out"),
 path('accept/<int:id>',ownerviews.accept, name="accept"),
 path('trip_remove/<int:id>',adminviews.trip_remove,name="trip_remove"),






]

