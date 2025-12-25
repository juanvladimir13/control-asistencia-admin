from django.contrib import admin
from django.urls import path, include
from asistencia import views

urlpatterns = [
    path('api/asistencia', views.marcar_asistencia, name='marcar_asistencia'),
    path('api/planillas', views.planillas, name='planillas'),
    path('api/planilla/asistencia', views.planilla_detalle, name='planilla_detalle'),
    path('', admin.site.urls),
]
