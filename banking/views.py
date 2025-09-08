from django.shortcuts import render

def index(request):
    return render(request, 'banking/index.html')

def add_bank(request):
    return render(request, 'banking/add.html')
