from django.contrib import admin
from .models import Owner, Home, Room, Device


@admin.register(Owner)
class OwnerAdmin(admin.ModelAdmin):
    list_display = ("full_name", "phone", "email")
    search_fields = ("full_name", "phone", "email")


@admin.register(Home)
class HomeAdmin(admin.ModelAdmin):
    list_display = ("address", "owner", "area", "floors")
    list_filter = ("floors",)
    search_fields = ("address", "owner__full_name")


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ("name", "home")
    list_filter = ("home",)
    search_fields = ("name", "home__address")


@admin.register(Device)
class DeviceAdmin(admin.ModelAdmin):
    list_display = ("name", "device_type", "home", "room", "is_active")
    list_filter = ("device_type", "is_active", "home")
    search_fields = ("name",)