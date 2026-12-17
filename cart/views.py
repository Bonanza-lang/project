from django.shortcuts import render

<<<<<<< Updated upstream
# Create your views here.
=======
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from books.models import Book


def cart_view(request):
    cart = request.session.get("cart", {})
    book_ids = [int(book_id) for book_id in cart.keys()]
    books = Book.objects.filter(pk__in=book_ids).prefetch_related("authors")
    books_by_id = {str(book.pk): book for book in books}

    cart_items = []
    total = Decimal("0.00")
    total_quantity = 0

    for book_id, quantity in cart.items():
        book = books_by_id.get(str(book_id))
        if book is None:
            continue

        quantity = int(quantity)
        price = book.price or Decimal("0.00")
        line_total = price * quantity
        total += line_total
        total_quantity += quantity
        cart_items.append({
            "book": book,
            "quantity": quantity,
            "line_total": line_total,
        })

    return render(request, "cart/cart.html", {
        "cart_items": cart_items,
        "total": total,
        "total_quantity": total_quantity,
    })


@require_POST
def add_to_cart(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    cart = request.session.get("cart", {})
    key = str(book.pk)
    cart[key] = int(cart.get(key, 0)) + 1
    request.session["cart"] = cart
    request.session.modified = True
    return redirect("cart:cart_view")


@require_POST
def remove_from_cart(request, book_id):
    cart = request.session.get("cart", {})
    cart.pop(str(book_id), None)
    request.session["cart"] = cart
    request.session.modified = True
    return redirect("cart:cart_view")


@require_POST
def clear_cart(request):
    request.session["cart"] = {}
    request.session.modified = True
    return redirect("cart:cart_view")
>>>>>>> Stashed changes
