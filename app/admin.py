from .models import *
from django.contrib import admin
from django.contrib.auth.models import User, Group
from django.utils.html import format_html

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name',)
    search_fields = ('name',)
    ordering = ('id',)
    list_editable = ('name',)

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('id', 'firstname', 'lastname', 'email', 'phone', 'password', 'is_active')
    search_fields = ('firstname', 'lastname')
    ordering = ('id',)

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    def cover_image_tag(self, obj):
        if obj.cover_image:
            return format_html('<img src="{}" alt="Not found" width="50" height="50" />', obj.cover_image.url)
        return ""
    list_display = ('id', 'title', 'description', 'price', 'author', 'category', 'cover_image_tag')
    search_fields = ('title', 'description')
    ordering = ('id',)
    list_editable = ('title', 'description', 'price')

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'bio')
    search_fields = ('full_name', 'bio')
    ordering = ('id',)
    list_editable = ('full_name', 'bio')

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('id', 'book', 'client', 'text', 'rating')
    search_fields = ('text', 'rating')
    ordering = ('id',)
    list_editable = ('text', 'rating')

admin.site.unregister(User)
admin.site.unregister(Group)