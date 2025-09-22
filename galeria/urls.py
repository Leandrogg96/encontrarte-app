from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('obras/', views.lista_obras, name='lista_obras'),
    path('obras/<int:pk>/', views.detalle_obra, name='detalle_obra'),
]
