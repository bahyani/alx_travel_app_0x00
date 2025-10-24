from django.db import models
from django.contrib.auth.models import User

class Listing(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    published_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Booking(models.Model):
    title = models.CharField(max_length=100)
    bookcontent = models.TextField()
    book_published_date = models.DateTimeField(auto_now_add=True)
    listing = models.ForeignKey(Listing, on_delete=models.CASCADE)
    def __str__(self):
        return self.title


class Review(models.Model):
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title
# Create your models here.
