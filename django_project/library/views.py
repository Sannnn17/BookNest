from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.contrib.auth import login
from django.contrib import messages
from .models import Book, BorrowRecord, Wishlist
from .forms import BookForm, UserRegistrationForm


def book_list(request):
    books = Book.objects.all()
    return render(request, 'library/book_list.html', {'books': books})


def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    borrowed = False
    in_wishlist = False
    if request.user.is_authenticated:
        borrowed = BorrowRecord.objects.filter(user=request.user, book=book, returned_date__isnull=True).exists()
        in_wishlist = Wishlist.objects.filter(user=request.user, book=book).exists()
    return render(request, 'library/book_detail.html', {'book': book, 'borrowed': borrowed, 'in_wishlist': in_wishlist})


@login_required
def borrow_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    # Basic availability check (not strict inventory management)
    BorrowRecord.objects.create(user=request.user, book=book, borrowed_date=timezone.now())
    messages.success(request, f"You have successfully borrowed '{book.title}'.")
    return redirect('library:book_detail', pk=pk)


@login_required
def return_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    record = BorrowRecord.objects.filter(user=request.user, book=book, returned_date__isnull=True).first()
    if record:
        record.returned_date = timezone.now()
        record.save()
        messages.success(request, f"You have returned '{book.title}'.")
    return redirect('library:book_detail', pk=pk)


@login_required
def my_borrowed(request):
    records = BorrowRecord.objects.filter(user=request.user).order_by('-borrowed_date')
    return render(request, 'library/borrowed_list.html', {'records': records})


@login_required
def add_to_wishlist(request, pk):
    book = get_object_or_404(Book, pk=pk)
    wishlist_item, created = Wishlist.objects.get_or_create(user=request.user, book=book)
    if created:
        messages.success(request, f"'{book.title}' has been added to your wishlist.")
    else:
        messages.info(request, f"'{book.title}' is already in your wishlist.")
    return redirect('library:book_detail', pk=pk)


@login_required
def remove_from_wishlist(request, pk):
    book = get_object_or_404(Book, pk=pk)
    Wishlist.objects.filter(user=request.user, book=book).delete()
    messages.success(request, f"'{book.title}' has been removed from your wishlist.")
    return redirect('library:book_detail', pk=pk)


@login_required
def my_wishlist(request):
    wishlist_items = Wishlist.objects.filter(user=request.user).select_related('book')
    return render(request, 'library/wishlist.html', {'wishlist_items': wishlist_items})


@login_required
def add_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Book added successfully!")
            return redirect('library:book_list')
    else:
        form = BookForm()
    return render(request, 'library/add_book.html', {'form': form})


def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registration successful! Welcome to bookNest.")
            return redirect('library:book_list')
    else:
        form = UserRegistrationForm()
    return render(request, 'registration/register.html', {'form': form})
