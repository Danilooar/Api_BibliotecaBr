from django.urls import path
from django.contrib import admin
from django.urls import path
from Books.views import BooksCreateListView, booksRetrieveUpdateDestroyView



urlpatterns = [
    path('admin/', admin.site.urls),
    path('books/', BooksCreateListView.as_view(), name='book-list'),
    path('books/<int:pk>/', booksRetrieveUpdateDestroyView.as_view(), name='book-detail'),
]
