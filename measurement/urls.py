from django.urls import path
from .views import SensorListView, SensorDetailView, AddMeasurementView

urlpatterns = [
    path('sensors/', SensorListView.as_view()),
    path('sensors/<pk>/', SensorDetailView.as_view()),
    path('measurements/', AddMeasurementView.as_view())
]
