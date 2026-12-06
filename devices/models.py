from django.db import models


class Owner(models.Model):
    full_name = models.CharField(max_length=150, verbose_name="ФИО")
    phone = models.CharField(max_length=20, blank=True, verbose_name="Телефон")
    email = models.EmailField(blank=True, verbose_name="Email")

    def __str__(self):
        return self.full_name

    class Meta:
        verbose_name = "Владелец"
        verbose_name_plural = "Владельцы"


class Home(models.Model):
    address = models.CharField(max_length=200, verbose_name="Адрес")
    area = models.FloatField(null=True, blank=True, verbose_name="Площадь (м²)")
    floors = models.PositiveIntegerField(default=1, verbose_name="Этажей")
    owner = models.ForeignKey(
        Owner,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="homes",
        verbose_name="Владелец"
    )

    def __str__(self):
        return self.address

    class Meta:
        verbose_name = "Дом"
        verbose_name_plural = "Дома"


class Room(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название")
    home = models.ForeignKey(
        Home,
        on_delete=models.CASCADE,
        related_name="rooms",
        verbose_name="Дом"
    )

    def __str__(self):
        return f"{self.name} ({self.home.address})"

    class Meta:
        verbose_name = "Комната"
        verbose_name_plural = "Комнаты"


class Device(models.Model):
    DEVICE_TYPES = [
        ("sensor", "Датчик"),
        ("temperature_sensor", "Датчик температуры"),
        ("humidity_sensor", "Датчик влажности"),
        ("motion_sensor", "Датчик движения"),
        ("smoke_sensor", "Датчик дыма"),
        ("light", "Освещение"),
        ("thermostat", "Термостат"),
        ("air_conditioner", "Кондиционер"),
        ("smart_plug", "Умная розетка"),
        ("humidifier", "Увлажнитель"),
        ("other", "Другое"),
    ]

    name = models.CharField(max_length=100, verbose_name="Название")
    device_type = models.CharField(
        max_length=50,
        choices=DEVICE_TYPES,
        verbose_name="Тип устройства"
    )
    is_active = models.BooleanField(default=True, verbose_name="Активно")
    
    room = models.ForeignKey(
        Room,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="devices",
        verbose_name="Комната"
    )
    home = models.ForeignKey(
        Home,
        on_delete=models.CASCADE,
        related_name="devices",
        verbose_name="Дом"
    )

    def __str__(self):
        return f"{self.name} ({self.get_device_type_display()})"

    class Meta:
        verbose_name = "Устройство"
        verbose_name_plural = "Устройства"