from django.shortcuts import render
from .models import *

def home_view(request):
    return render(request, 'biblioteka/index.html')

def catalog_view(request):
    books = Book.objects.all()
    return render(request, 'biblioteka/catalog.html', {'books': books})



# Create your views here.
