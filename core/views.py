from rest_framework import viewsets
from .models import Author, Book
from .serializers import AuthorSerializer, BookSerializer

class AuthorViewSet(viewsets.ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()  # ✅ Add this line
    serializer_class = BookSerializer

    def get_queryset(self):
        genre = self.request.query_params.get('genre')
        if genre:
            return Book.objects.filter(genre__iexact=genre)
        return Book.objects.all()