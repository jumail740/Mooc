from django.shortcuts import render,redirect,get_object_or_404
from .models import Books
from django.db.models import Count
# Create your views here.
def books(req):
    status_filter=req.GET.get('status')
    
    if status_filter:
        books=Books.objects.filter(status=status_filter)
    else:
        books=Books.objects.all()
        
    books=books.order_by('-rating')
    stats=Books.objects.values('status').annotate(count=Count('status'))
    
    return render(req,'books.html',{
        'books':books,
        'stats':stats
    })
    
    
def add_book(request):
    if request.method == "POST":
        title = request.POST.get('title')
        author = request.POST.get('author')
        status = request.POST.get('status')
        rating = request.POST.get('rating')

        if status != "Completed" or rating == "":
            rating = None
        else:
            rating = int(rating)



        Books.objects.create(
            title=title,
            author=author,
            status=status,
            rating=rating
        )
        return redirect('books')

    return render(request, 'add.html')


def edit_book(request, id):
    book = get_object_or_404(Books, id=id)

    if request.method == "POST":
        book.title = request.POST.get('title')
        book.author = request.POST.get('author')
        book.status = request.POST.get('status')
        rating = request.POST.get('rating')

       
        if book.status != "Completed" or rating == "":
            book.rating = None
        else:
            book.rating = int(rating)

        book.save()
        return redirect('books')

    return render(request, 'edit.html', {'book': book})


def delete_book(request, id):
    book = get_object_or_404(Books, id=id)
    book.delete()
    return redirect('book_list')