from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from books.models import Book
from books.models import Genre, Book
from django.shortcuts import render
from books.models import Book

def index(request):
    query = request.GET.get('q', '').strip()
    books = Book.objects.all()
    if query:
        books = books.filter(title__icontains=query)
    books.order_by('-created_at')[:10] 
    return render(request, 'main/index.html', {
        'books': books,
        'query': query,
    })

def contact(request):  
    return render(request, 'main/contact.html')

