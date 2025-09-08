
from django.urls import path
from . import views

app_name = 'sales'

urlpatterns = [
    path('', views.invoices_list, name='list_invoices'),      # {% url 'sales:list_invoices' %}
    path('create/', views.create_invoice, name='create_invoice'),  # {% url 'sales:create_invoice' %}
]
