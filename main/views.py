from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from books.models import Book
from books.models import Genre, Book
def index(request):
    return render(request, 'main/index.html')
    

def contact(request):  
    return render(request, 'main/contact.html')

