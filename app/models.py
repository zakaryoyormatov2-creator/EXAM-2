from django.db import models
from django.contrib.auth.hashers import make_password, check_password
import uuid

class Client(models.Model):
    firstname = models.CharField(max_length=50, null=False)
    lastname = models.CharField(max_length=50, null=False)
    email = models.EmailField(max_length=254, null=False)
    phone = models.CharField(max_length=15, null=False)
    password = models.CharField(max_length=240, null=False)
    is_active = models.BooleanField(default=False)
    email_token = models.UUIDField(default=uuid.uuid4)
    reset_token = models.UUIDField(null=True, blank=True)

    def set_password(self, raw_password):
        self.password = make_password(raw_password)

    def check_password(self, raw_password):
        return check_password(raw_password, self.password)
    
    def __str__(self):
        return self.firstname

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    
class Author(models.Model):
    full_name = models.CharField(max_length=100)
    bio = models.CharField(max_length=500)

    def __str__(self):
        return self.full_name
    
class Book(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(max_length=1000)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    cover_image = models.ImageField(upload_to='book_image/')
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return self.title
    
class Review(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    text = models.TextField(max_length=1000)
    rating = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.text
    
