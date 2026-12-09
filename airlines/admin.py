from django.contrib import admin
from .models import Airport, Flight, Passengers
# Register your models here.

class FlightDisplay(admin.ModelAdmin):
    list_display = ("id", "origin", "destination", "duration")

class PassengersDisplay(admin.ModelAdmin):
    list_filter = ("flights",)
admin.site.register(Airport)
admin.site.register(Flight, FlightDisplay)
admin.site.register(Passengers, PassengersDisplay)