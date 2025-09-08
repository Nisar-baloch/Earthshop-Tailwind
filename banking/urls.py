from django.urls import path
from . import views

app_name = 'banking'

urlpatterns = [
    path('', views.index, name='list'),
    path('add/', views.add_bank, name='add'),
]
