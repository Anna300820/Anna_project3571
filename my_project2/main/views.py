from django.shortcuts import render
from .models import Product

def index(request):
    Products = Product.objects.all()
    return render(request, 'index.html', {'items': Products})

def base(request):
    return render(request,'base.html')

def item_detail(request, pk):
    item = Product.objects.get(id=pk)
    return render(request, 'item_detail.html', {'item': item})