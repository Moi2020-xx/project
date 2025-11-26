
from django.contrib import admin
from django.urls import path

from . import views

urlpatterns = [
    # path('', views.index, name='index'),       # raíz /
    path('inicio/', views.inicio, name='inicio'),
   
]
