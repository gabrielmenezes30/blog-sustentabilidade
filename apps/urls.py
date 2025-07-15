from django.urls import path
from . import views

app_name = 'apps'

urlpatterns = [
    path('', views.lista_apps, name='lista_apps'),
    path('calculadora-carbono/', views.calculadora_carbono, name='calculadora_carbono'),
    path('calculadora-carbono/resultado/<int:calculo_id>/', views.resultado_carbono, name='resultado_carbono'),
    path('calculadora-carbono/comparar/', views.comparar_calculos, name='comparar_calculos'),
    path('api/calcular-pegada/', views.api_calcular_pegada, name='api_calcular_pegada'),
]
