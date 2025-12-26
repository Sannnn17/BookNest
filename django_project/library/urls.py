from django.urls import path
from . import views

app_name = 'library'

urlpatterns = [
    path('', views.book_list, name='book_list'),
    path('book/<int:pk>/', views.book_detail, name='book_detail'),
    path('book/<int:pk>/borrow/', views.borrow_book, name='borrow_book'),
    path('book/<int:pk>/return/', views.return_book, name='return_book'),
    path('book/<int:pk>/add-to-wishlist/', views.add_to_wishlist, name='add_to_wishlist'),
    path('book/<int:pk>/remove-from-wishlist/', views.remove_from_wishlist, name='remove_from_wishlist'),
    path('my-borrowed/', views.my_borrowed, name='my_borrowed'),
    path('my-wishlist/', views.my_wishlist, name='my_wishlist'),
    path('add-book/', views.add_book, name='add_book'),
    path('register/', views.register, name='register'),
]
