from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    OwnerViewSet, HomeViewSet, RoomViewSet, DeviceViewSet,
    add_sensor_reading, get_sensor_readings,
    home_list_page, device_list_page, sensor_chart_page
)

router = DefaultRouter()
router.register(r"owners", OwnerViewSet)
router.register(r"homes", HomeViewSet)
router.register(r"rooms", RoomViewSet)
router.register(r"devices", DeviceViewSet)

urlpatterns = [
    path("", include(router.urls)),
    path("sensors/add/", add_sensor_reading, name="add_sensor_reading"),
    path("sensors/", get_sensor_readings, name="get_sensor_readings"),
# HTML-страницы
    path("pages/homes/", home_list_page, name="home_list_page"),
    path("pages/devices/", device_list_page, name="device_list_page"),
    path("pages/sensors/", sensor_chart_page, name="sensor_chart_page"),
]