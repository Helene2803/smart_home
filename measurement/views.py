from rest_framework.generics import ListAPIView, RetrieveAPIView
from .models import Sensor, Measurement
from .serializers import SensorSerializer, SensorDetailSerializer, MeasurementSerializer
from rest_framework.response import Response


class SensorListView(ListAPIView):
    queryset = Sensor.objects.all()
    serializer_class = SensorSerializer

    # Создать датчик.
    def post(self, request):
        ser = SensorSerializer(data=request.data)
        if ser.is_valid():
            ser.save()
        return Response({'status': 'OK'})


class SensorDetailView(RetrieveAPIView):
    queryset = Sensor.objects.all()
    serializer_class = SensorDetailSerializer

    # Изменить датчик.
    def put(self, request, pk=None):
        sensor = self.get_object()
        ser = SensorSerializer(instance=sensor, data=request.data, partial=True)
        if ser.is_valid():
            ser.save()
        return Response({'status': 'OK'})


class AddMeasurementView(ListAPIView):
    queryset = Measurement.objects.all()
    serializer_class = MeasurementSerializer

    # Добавить измерение.
    def post(self, request):
        ser = MeasurementSerializer(data=request.data)
        if ser.is_valid():
            ser.save()
        return Response({'status': 'OK'})






