from rest_framework import viewsets
from .models import Owner, Home, Room, Device
from .serializers import OwnerSerializer, HomeSerializer, RoomSerializer, DeviceSerializer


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