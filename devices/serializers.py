from rest_framework import serializers
from .models import Owner, Home, Room, Device


class OwnerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Owner
        fields = "__all__"


class HomeSerializer(serializers.ModelSerializer):
    owner_name = serializers.CharField(source="owner.full_name", read_only=True)

    class Meta:
        model = Home
        fields = ["id", "address", "area", "floors", "owner", "owner_name"]


class RoomSerializer(serializers.ModelSerializer):
    home_address = serializers.CharField(source="home.address", read_only=True)

    class Meta:
        model = Room
        fields = ["id", "name", "home", "home_address"]


class DeviceSerializer(serializers.ModelSerializer):
    home_address = serializers.CharField(source="home.address", read_only=True)
    room_name = serializers.CharField(source="room.name", read_only=True)
    device_type_display = serializers.CharField(source="get_device_type_display", read_only=True)

    class Meta:
        model = Device
        fields = [
            "id", "name", "device_type", "device_type_display",
            "is_active", "home", "home_address", "room", "room_name"
        ]