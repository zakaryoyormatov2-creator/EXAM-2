from .views import (register, verify_email, log_out, login_view,
                    reset_confirm, reset_request, change_password, search_views,
                    list_author, list_book, list_category, list_review,
                    create_author, create_book, create_review, update_author,
                    update_book, update_review, delete_author, delete_book, delete_review,
                    home_page,book_detail)
from django.urls import path

urlpatterns = [
    path('', login_view, name='login'),
    path('register/', register, name='register'),
    path('verify/<uuid:token>/', verify_email, name='verify_email'),
    path('reset_request/', reset_request, name='reset_request'),
    path('reset/<uuid:token>/', reset_confirm, name='confirm'),
    path('change_password/', change_password, name='change'),
    path('logout/', log_out, name='logout'),
    
    path('search/', search_views, name='search_results'),
    
    path('home/', home_page, name='home'),
    
    path('category/list/', list_category, name='category_list'),
    
    path('author/list/', list_author, name='author_list'),
    path('author/create/', create_author, name='author_create'),
    path('author/update/<int:pk>/', update_author, name='author_update'),
    path('author/delete/<int:pk>/', delete_author, name='author_delete'),
    
    path('book/list/', list_book, name='book_list'),
    path('book/create/', create_book, name='book_create'),
    path('book/update/<int:pk>/', update_book, name='book_update'),
    path('book/delete/<int:pk>/', delete_book, name='book_delete'),
    path('book/<int:pk>/', book_detail, name='book_detail'),

    path('review/list/', list_review, name='review_list'),
    path('review/create/', create_review, name='review_create'),
    path('review/update/<int:pk>/', update_review, name='review_update'),
    path('review/delete/<int:pk>/', delete_review, name='review_delete'),
]