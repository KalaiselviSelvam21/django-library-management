
from django.shortcuts import render, redirect, get_object_or_404
from .models import Book
from .forms import BookForm



def home(request):

    query = request.GET.get('q')
    if query:
        books = Book.objects.filter(
            title__icontains=query
        ) | Book.objects.filter(
            author__icontains=query
        )
    else:
        books = Book.objects.all()
    
    available_books = Book.objects.filter(is_available=True)
    context = {
        'books': books,
        'available_books': available_books
    }
    return render(request, 'books/home.html', context)



def add_book(request):

    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = BookForm()
    return render(request, 'books/add_book.html', {'form': form})



def update_book(request, id):

    book = get_object_or_404(Book, id=id) 
    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = BookForm(instance=book)
    return render(request, 'books/update_book.html', {'form': form})



def delete_book(request, id):

    book = get_object_or_404(Book, id=id)
    book.delete()
    return redirect('home')



def toggle_status(request, id):

    book = get_object_or_404(Book, id=id)
    book.is_available = not book.is_available
    book.save()
    return redirect('home')