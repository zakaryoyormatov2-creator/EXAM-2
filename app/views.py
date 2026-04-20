from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from .filter import *
from django.db import models
from django.core.mail import send_mail
import uuid

def register(request):
    if request.method == "POST":
        firstname = request.POST.get('firstname')
        lastname = request.POST.get('lastname')
        phone = request.POST.get('phone')
        email = request.POST['email']
        password = request.POST['password']
        
        client = Client.objects.create(
            firstname = firstname,
            lastname = lastname,
            phone = phone,
            email = email
        )

        client.set_password(password)
        client.save()

        link = f"https://sludge-swifter-bagful.ngrok-free.dev/verify/{client.email_token}/"

        send_mail(
            'Verify your email',
            f'Click to verify: {link}',
            None,
            [email]
        )

        return redirect('login')
    return render(request, 'register.html')

def verify_email(request, token):
    client = Client.objects.filter(email_token = token).first()

    if client:
        client.is_active = True
        client.save()

        return redirect('login')
    return render(request, 'register.html')

# def login_view(request):
#     if request.method == "POST":
#         email = request.POST['email']
#         password = request.POST['password']

#         client = Client.objects.filter(email=email).first()

#         if client and client.check_password(password):
#             if not client.is_active:
#                 return redirect('login')
#             request.session['client_id'] = client.id
#             return redirect('home')
#         return render(request, 'login.html', {'error': 'Email ё пароль нодуруст'})
#     return render(request, 'login.html')

def login_view(request):
    if request.method == "POST":
        email = request.POST['email']
        password = request.POST['password']

        client = Client.objects.filter(email=email).first()

        print("CLIENT:", client)

        if client:
            print("PASSWORD CHECK:", client.check_password(password))
            print("ACTIVE:", client.is_active)

        if client and client.check_password(password):
            request.session['client_id'] = client.id
            return redirect('home')

        return render(request, 'login.html', {'error': 'Invalid password'})

    return render(request, 'login.html')

def reset_request(request):
    if request.method == "POST":
        email = request.POST['email']
        client = Client.objects.filter(email=email).first()
        
        if client:
            client.reset_token = uuid.uuid4()
            client.save()

            link = f"http://127.0.0.1:8000/reset/{client.reset_token}/"

            send_mail(
                'Reset password',
                f'Reset here: {link}',
                None,
                [email]
            )
        return redirect('confirm', token=client.reset_token)
    return render(request, 'reset_request.html')

def reset_confirm(request, token):
    client = Client.objects.filter(reset_token = token).first()

    if not client:
        return redirect('reset_request')
    if request.method == "POST":
        new_password = request.POST['password']
        client.set_password(new_password)
        client.reset_token = None
        client.save()

        return redirect('home')
    return render(request, 'reset_confirm.html')

def change_password(request):
    client_id = request.session.get('client_id')

    if not client_id:
        return redirect('login')
    
    client = Client.objects.get(id = client_id)

    if request.method == 'POST':
        old = request.POST['old_password']
        new = request.POST['new_password']

        if not client.check_password(old):
            return redirect('login')
        
        client.set_password(new)
        client.save()

        return redirect('home')
    return render(request, 'change_password.html')

def log_out(request):
    request.session.flush()
    return redirect('login')

def search_views(request):
    query = request.GET.get('q', '')
    books = Book.objects.filter(title__icontains=query)
    authors = Author.objects.filter(full_name__icontains=query)
    categories = Category.objects.filter(name__icontains=query)
    return render(request, 'search_results.html', {
        'query': query,
        'books': books,
        'authors': authors,
        'categories': categories,
    })
    
def home_page(request):
    return render(request, 'home.html')

def list_category(request):
    categorys = Category.objects.all()
    category_filter = FilterCategory(request.GET, queryset=categorys)
    a = {'filter': category_filter, 'category': category_filter.qs}
    return render(request, 'category_list.html', a)

def list_author(request):
    authors = Author.objects.all()
    author_filter = FilterAuthor(request.GET, queryset=authors)
    a = {'filter': author_filter, 'author': author_filter.qs}
    return render(request, 'author_list.html', a)

def list_book(request):
    books = Book.objects.all()
    book_filter = FilterBook(request.GET, queryset=books)
    a = {'filter': book_filter, 'book': book_filter.qs}
    return render(request, 'book_list.html', a)

def list_review(request):
    reviews = Review.objects.all()
    review_filter = FilterReview(request.GET, queryset=reviews)
    a = {'filter': review_filter, 'review': review_filter.qs}
    return render(request, 'review_list.html', a)

def create_author(request):
    if request.method == "POST":
        full_name = request.POST.get('fullname')
        bio = request.POST.get('bio')
        Author.objects.create(full_name = full_name, bio = bio)
        return redirect('author_list')
    return render(request, 'author_create.html')

def create_book(request):
    if request.method == "POST":
        title =request.POST.get('title')
        description = request.POST.get('description')
        price = request.POST.get('price')
        author_name = request.POST.get('author')
        category_name = request.POST.get('category')
        cover_image = request.FILES.get('image')

        if not author_name or not category_name:
            return render(request, 'book_create.html', {
                'error': "Author or category not found"
            })
        
        author, author_created = Author.objects.get_or_create(full_name = author_name)

        category, category_created = Category.objects.get_or_create(name = category_name)

        Book.objects.create(title=title, description=description, price=price, author=author, category=category, cover_image=cover_image)
        return redirect('book_list')
    
    author_id = request.POST.get("author")
    category_id = request.POST.get("category")

    return render(request, 'book_create.html')

def create_review(request):
    if request.method == "POST":
        book_id = request.POST.get('book_id')
        client_id = request.session.get('client_id')
        text = request.POST.get('text')
        rating = request.POST.get('rating')
        Review.objects.create(book_id=book_id, client_id=client_id, text=text, rating=rating)
        return redirect('review_list')
    context={
        'book': Book.objects.all(),
        'client': Client.objects.all(),
    }
    return render(request, 'review_create.html', context)

def update_author(request, pk):
    authors = get_object_or_404(Author, id=pk)
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        bio = request.POST.get('bio')

        authors.full_name = full_name
        authors.bio = bio
        authors.save()
        return redirect('author_detail', pk=authors.id)
    return render(request, 'author_update.html', {'author': authors})

def update_book(request, pk):
    books = get_object_or_404(Book, id=pk)
    if request.method == "POST":
        title = request.POST.get('title')
        description = request.POST.get('description')
        price = request.POST.get('price')
        cover_image = request.FILES.get('image')
        author_id = request.POST.get('author')
        category_id = request.POST.get('category')

        books.title = title
        books.description = description
        books.price = price
        books.author_id = author_id
        books.category_id = category_id
        if cover_image:
            books.cover_image = cover_image
        books.save()
        return redirect('book_detail', pk=books.id)
    context={
        'book': books,
        'author': Author.objects.all(),
        'category': Category.objects.all(),
    }
    return render(request, 'book_update.html', context)

def update_review(request, pk):
    reviews = get_object_or_404(Review, id=pk)
    if request.method == "POST":
        book = request.POST.get('book_id')
        client = request.POST.get('client_id')
        text = request.POST.get('text')
        rating = request.POST.get('rating')

        reviews.book_id = book
        reviews.client_id = client
        reviews.text = text
        reviews.rating = rating
        reviews.save()
        return redirect('review_detail', pk=reviews.id)
    context = {
        'book': Book.objects.all(),
        'client': Client.objects.all(),
    }
    return render(request, 'review_update.html', context)

def delete_author(request, pk):
    authors = get_object_or_404(Author, id=pk)
    if request.method == "POST":
        authors.delete()
        return redirect('author_list')
    return render(request, 'author_delete.html', {'author': authors})

def delete_book(request, pk):
    books = get_object_or_404(Book, id=pk)
    if request.method == "POST":
        books.delete()
        return redirect('book_list')
    return render(request, 'book_delete.html', {'book': books})

def delete_review(request, pk):
    reviews = get_object_or_404(Review, id=pk)
    if request.method == "POST":
        reviews.delete()
        return redirect('review_list')
    return render(request, 'review_delete.html', {'review': reviews})

def book_detail(request, pk):
    book = Book.objects.select_related('author', 'category').get(id=pk)
    reviews = Review.objects.filter(book=book).select_related('client')

    return render(request, 'book_detail.html', {
        'book': book,
        'reviews': reviews
    })