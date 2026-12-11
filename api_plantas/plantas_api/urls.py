from django.urls import path
from .views import PlantaListApiView, PlantaDetailApiView

urlpatterns = [
    path('api', PlantaListApiView.as_view()),                        # GET, POST
    path('api/<int:planta_id>/', PlantaDetailApiView.as_view()),     # GET, PUT, DELETE
]
