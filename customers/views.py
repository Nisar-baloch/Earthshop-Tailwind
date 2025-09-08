from django.shortcuts import render

def index(request):
    return render(request, 'customers/index.html')

def add_customer(request):
    return render(request, 'customers/add.html')
