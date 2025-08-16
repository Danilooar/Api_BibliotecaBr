from django.db import models


class Book(models.Model):

    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    pages = models.IntegerField()
    genre = models.CharField(max_length=100)
    
def __str__(self):
    return f"{self.titulo} - {self.autor}"  # Mostra "Dom Casmurro - Machado de Assis"