from django.shortcuts import render, get_object_or_404
from .models import Book, Genre
# Create your views here.

app_name = 'books'

def genre_detail(request, genre_slug):
    genre = get_object_or_404(Genre, slug=genre_slug)
    books = Book.objects.filter(genres=genre).prefetch_related('authors')
    return render(request, 'books/genre_detail.html', {
        'genre': genre,
        'books': books,
    })

def book_detail(request, book_slug):
    book = get_object_or_404(Book, slug=book_slug)
    return render(request, 'books/book_detail.html', {'book': book})