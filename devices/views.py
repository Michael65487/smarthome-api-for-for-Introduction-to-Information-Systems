from rest_framework import viewsets
from .models import Owner, Home, Room, Device
from .serializers import OwnerSerializer, HomeSerializer, RoomSerializer, DeviceSerializer
from django.shortcuts import render, redirect
from django.contrib import messages


class OwnerViewSet(viewsets.ModelViewSet):
    queryset = Owner.objects.all()
    serializer_class = OwnerSerializer


class HomeViewSet(viewsets.ModelViewSet):
    queryset = Home.objects.select_related("owner").all()
    serializer_class = HomeSerializer


class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.select_related("home").all()
    serializer_class = RoomSerializer


class DeviceViewSet(viewsets.ModelViewSet):
    queryset = Device.objects.select_related("home", "room").all()
    serializer_class = DeviceSerializer


from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .influx import write_sensor_data, query_sensor_data


@api_view(["POST"])
def add_sensor_reading(request):
    """
    Добавить показание датчика в InfluxDB
    Пример тела запроса:
    {
        "device_id": 1,
        "measurement": "temperature",
        "value": 23.5,
        "location": "Гостиная"
    }
    """
    device_id = request.data.get("device_id")
    measurement = request.data.get("measurement")
    value = request.data.get("value")
    location = request.data.get("location")

    if not all([device_id, measurement, value is not None]):
        return Response(
            {"error": "Нужны поля: device_id, measurement, value"},
            status=status.HTTP_400_BAD_REQUEST
        )

    try:
        write_sensor_data(device_id, measurement, float(value), location)
        return Response({"status": "ok", "message": "Показание записано"}, status=status.HTTP_201_CREATED)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(["GET"])
def get_sensor_readings(request):
    """
    Получить показания из InfluxDB
    Параметры:
      ?device_id=1
      &measurement=temperature
      &hours=24
    """
    device_id = request.query_params.get("device_id")
    measurement = request.query_params.get("measurement")
    hours = int(request.query_params.get("hours", 24))

    try:
        data = query_sensor_data(
            device_id=int(device_id) if device_id else None,
            measurement=measurement,
            hours=hours
        )
        return Response(data)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)



def home_list_page(request):
    """Страница со списком домов"""
    homes = Home.objects.select_related("owner").all()
    return render(request, "devices/home_list.html", {"homes": homes})


def device_list_page(request):
    """Страница со списком устройств + форма добавления"""
    devices = Device.objects.select_related("home", "room").all()
    homes = Home.objects.all()
    rooms = Room.objects.select_related("home").all()

    if request.method == "POST":
        name = request.POST.get("name")
        device_type = request.POST.get("device_type")
        home_id = request.POST.get("home")
        room_id = request.POST.get("room") or None

        if name and device_type and home_id:
            Device.objects.create(
                name=name,
                device_type=device_type,
                home_id=home_id,
                room_id=room_id if room_id else None,
                is_active=True
            )
            messages.success(request, f"Устройство «{name}» успешно добавлено")
            return redirect("device_list_page")

    return render(request, "devices/device_list.html", {
        "devices": devices,
        "homes": homes,
        "rooms": rooms,
        "device_types": Device.DEVICE_TYPES,
    })


def sensor_chart_page(request):
    """Страница с графиком показаний датчиков"""
    devices = Device.objects.filter(
        device_type__in=["temperature_sensor", "humidity_sensor", "sensor", "smoke_sensor", "motion_sensor"]
    )
    return render(request, "devices/sensor_chart.html", {"devices": devices})