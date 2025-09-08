from django.urls import path
from . import views

app_name = 'customers'

urlpatterns = [
    path('', views.index, name='list'),
    path('add/', views.add_customer, name='add'),
]
