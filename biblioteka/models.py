from django.db import models
from django.conf import settings

class Author(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=200)

    def __str__(self):
        return f"{str(self.first_name)} {str(self.last_name)}"

class Book(models.Model):
    name = models.CharField(max_length=100)
    author = models.ManyToManyField(Author)
    image = models.ImageField(upload_to='book/', default='book/book-cover.jpeg')
    description = models.TextField(max_length=500)

    def __str__(self):
        return self.name
# # Create your models here.
