from django.shortcuts import render, redirect
from django.contrib import messages
from books.models import Book

def index(request):
    return render(request, 'main/index.html')
    

def contact(request):  # <--- Добавь эту вьюху
    return render(request, 'main/contact.html')