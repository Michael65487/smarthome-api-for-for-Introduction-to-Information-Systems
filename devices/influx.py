from datetime import datetime
from django.conf import settings
from influxdb_client import InfluxDBClient, Point, WritePrecision
from influxdb_client.client.write_api import SYNCHRONOUS


def get_influx_client():
    return InfluxDBClient(
        url=settings.INFLUXDB_URL,
        token=settings.INFLUXDB_TOKEN,
        org=settings.INFLUXDB_ORG
    )


def write_sensor_data(device_id: int, measurement: str, value: float, location: str = None):
    """
    Записывает показание датчика в InfluxDB
    """
    client = get_influx_client()
    write_api = client.write_api(write_options=SYNCHRONOUS)

    point = (
        Point(measurement)
        .tag("device_id", str(device_id))
        .field("value", float(value))
    )

    if location:
        point = point.tag("location", location)

    point = point.time(datetime.utcnow(), WritePrecision.NS)

    write_api.write(bucket=settings.INFLUXDB_BUCKET, org=settings.INFLUXDB_ORG, record=point)
    client.close()
    return True


def query_sensor_data(device_id: int = None, measurement: str = None, hours: int = 24):
    """
    Читает данные из InfluxDB за последние N часов
    """
    client = get_influx_client()
    query_api = client.query_api()

    filters = []
    if device_id is not None:
        filters.append(f'r["device_id"] == "{device_id}"')
    if measurement:
        filters.append(f'r["_measurement"] == "{measurement}"')

    filter_str = " and ".join(filters) if filters else "true"

    query = f'''
    from(bucket: "{settings.INFLUXDB_BUCKET}")
      |> range(start: -{hours}h)
      |> filter(fn: (r) => {filter_str})
      |> sort(columns: ["_time"], desc: true)
      |> limit(n: 100)
    '''

    tables = query_api.query(query, org=settings.INFLUXDB_ORG)
    client.close()

    results = []
    for table in tables:
        for record in table.records:
            results.append({
                "time": record.get_time().isoformat(),
                "measurement": record.get_measurement(),
                "device_id": record.values.get("device_id"),
                "location": record.values.get("location"),
                "value": record.get_value(),
            })

    return results