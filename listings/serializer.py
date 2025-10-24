from rest_framework import serializers
from .models import Listing, Booking, Review

class ListingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Listing
        fields = ['title', 'content', 'published_date']


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ['title', 'bookcontent', 'book_published_date']


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['title']