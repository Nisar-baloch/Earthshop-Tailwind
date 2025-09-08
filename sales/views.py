from django.shortcuts import render

def invoices_list(request):
    # name matches: {% url 'sales:list_invoices' %}
    return render(request, 'sales/invoices_list.html')

def create_invoice(request):
    # name matches: {% url 'sales:create_invoice' %}
    return render(request, 'sales/create_invoice.html')


# from django.shortcuts import render

# # Create your views here.
# from django.shortcuts import render, get_object_or_404
# from .models import Invoice

# def print_invoice(request, pk):
#     invoice = get_object_or_404(Invoice, pk=pk)
#     return render(request, 'sales/print_invoice.html', {'invoice': invoice})



# def index(request):
#     return render(request, 'sales/index.html')
