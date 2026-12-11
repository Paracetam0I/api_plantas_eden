from django.contrib import admin
from django.urls import path, include
from plantas_api import urls as plantas_urls

urlpatterns = [
    path('admin/', admin.site.urls),
    path('plantas/', include(plantas_urls)),             # /plantas/api y /plantas/api/<id>/
    path('api-auth/', include('rest_framework.urls')),   # Login de la vista navegable de DRF
]
