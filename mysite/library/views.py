
from django.shortcuts import render
from .models import Book, Category

def library_view(request):
    books = Book.objects.all()
    categories = Category.objects.all()
    return render(request, 'library/library.html', {
        'books': books,
        'categories': categories
    })
