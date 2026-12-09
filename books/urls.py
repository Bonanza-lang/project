from django.urls import path
from . import views

app_name = 'books'

urlpatterns = [
    path('book/<slug:slug>/', views.book_detail, name='book_detail'),
    path('genre/<slug:genre_slug>/', views.genre_detail, name='genre_detail'),
    path('book/<slug:book_slug>/', views.book_detail, name='book_detail')
]