import django_filters
from .models import *

class FilterCategory(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr='icontains', label='Enter category name: ')

    class Meta:
        model = Category
        fields = ['name']

class FilterAuthor(django_filters.FilterSet):
    full_name = django_filters.CharFilter(lookup_expr='icontains', label="Enter author's name: ")
    bio = django_filters.CharFilter(lookup_expr='icontains', label="Enter author's bio : ")

    class Meta:
        model = Author
        fields = ['full_name', 'bio']

class FilterBook(django_filters.FilterSet):
    title = django_filters.CharFilter(lookup_expr='icontains', label="Enter book's bio : ")
    description = django_filters.CharFilter(lookup_expr='icontains', label="Enter any word from description : ")
    mx_price = django_filters.NumberFilter(field_name='price', lookup_expr='lte', label='Price to : ')
    mn_price = django_filters.NumberFilter(field_name="price", lookup_expr="gte", label="Price from : ")

    class Meta:
        model = Book
        fields = ['title', 'description']

class FilterReview(django_filters.FilterSet):
    text = django_filters.CharFilter(lookup_expr='icontains', label="Enter any word: ")
    mx_rating = django_filters.NumberFilter(field_name='rating', lookup_expr="lte", label="Enter max rating: ")
    mn_rating = django_filters.NumberFilter(field_name='rating', lookup_expr="gte", label="Enter min rating: ")

    class Meta:
        model = Review
        fields = ['text']