from rest_framework import serializers
from measurement.models import Sensor, Measurement
from rest_framework.relations import PrimaryKeyRelatedField


class SensorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sensor
        fields = ['id', 'name', 'description']


class MeasurementSerializer(serializers.ModelSerializer):
    sensor = PrimaryKeyRelatedField(queryset=Sensor.objects.all(), write_only=True, label='ID датчика')

    class Meta:
        model = Measurement
        fields = ['sensor', 'temperature', 'created_at', 'image']


class SensorDetailSerializer(serializers.ModelSerializer):
    measurements = MeasurementSerializer(read_only=True, many=True)

    class Meta:
        model = Sensor
        fields = ['id', 'name', 'description', 'measurements']

