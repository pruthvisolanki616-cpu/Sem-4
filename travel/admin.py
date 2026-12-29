from django.contrib import admin

from .models import Booking, Destination


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ("name", "country", "price", "rating")


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "destination", "date", "travelers", "created_at")

# Register your models here.
