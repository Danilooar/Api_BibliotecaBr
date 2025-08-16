from rest_framework import generics 
from .models import Book
from .serialize import BookSerializer
from django_filters.rest_framework import DjangoFilterBackend

class BooksCreateListView(generics.ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['title', 'author', 'genre']

class booksRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer



# Create your views here.
