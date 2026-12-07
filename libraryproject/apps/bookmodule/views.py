
from django.shortcuts import render
from .models import Book, Address, Student
from django.db.models import Q, Count, Sum, Avg, Max, Min
from .models import Publisher, Author
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .forms import BookForm

from django.db.models import (
    Q, Count, Sum, Avg, Max, Min,
    F, Value, FloatField, ExpressionWrapper,
    OuterRef, Subquery, Prefetch
)

from django.db.models.functions import Coalesce
def index(request):
    return render(request, "bookmodule/index.html")


def list_books(request):
    return render(request, "bookmodule/list_books.html")


def viewbook(request, bookId):
    return render(request, "bookmodule/one_book.html")


def aboutus(request):
    return render(request, "bookmodule/aboutus.html")


def html5_links(request):
    return render(request, 'bookmodule/html5/links.html')

def html5_text_formatting(request):
    return render(request, 'bookmodule/html5/text_formatting.html')

def html5_listing(request):
    return render(request, 'bookmodule/html5/listing.html')

def html5_tables(request):
    return render(request, 'bookmodule/html5/tables.html')

def search(request):
    if request.method == "POST":
        string = request.POST.get('keyword').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')

        # Filter books
        books = __getBooksList()
        newBooks = []

        for item in books:
            contained = False

            if isTitle and string in item['title'].lower():
                contained = True

            if not contained and isAuthor and string in item['author'].lower():
                contained = True

            if contained:
                newBooks.append(item)

        return render(request, 'bookmodule/bookList.html', {'books': newBooks})

    return render(request, 'bookmodule/search.html')

def __getBooksList():
    book1 = {
        'id': 12344321,
        'title': 'Continuous Delivery',
        'author': 'J.Humble and D. Farley'
    }

    book2 = {
        'id': 56788765,
        'title': 'Reversing: Secrets of Reverse Engineering',
        'author': 'E. Eilam'
    }

    book3 = {
        'id': 43211234,
        'title': 'The Hundred-Page Machine Learning Book',
        'author': 'Andriy Burkov'
    }

    return [book1, book2, book3]

def simple_query(request):
    mybooks = Book.objects.filter(title__icontains='and')

    return render(
        request,
        'bookmodule/bookList.html',
        {'books': mybooks}
    )

def complex_query(request):

    mybooks = Book.objects.filter(
        author__isnull=False
    ).filter(
        title__icontains='and'
    ).filter(
        edition__gte=2
    ).exclude(
        price__lte=100
    )[:10]

    if len(mybooks) >= 1:
        return render(
            request,
            'bookmodule/bookList.html',
            {'books': mybooks}
        )
    else:
        return render(
            request,
            'bookmodule/index.html'
        )
    
    # Lab 8 - Task 1
def lab8_task1(request):
    books = Book.objects.filter(Q(price__lte=80))

    return render(request, 'bookmodule/lab8/task1.html', {
        'books': books
    })


# Lab 8 - Task 2
def lab8_task2(request):
    books = Book.objects.filter(
        Q(edition__gt=3) &
        (Q(title__icontains='qu') |
         Q(author__icontains='qu'))
    )

    return render(request, 'bookmodule/lab8/task2.html', {
        'books': books
    })


# Lab 8 - Task 3
def lab8_task3(request):
    books = Book.objects.filter(
        ~Q(edition__gt=3) &
        (~Q(title__icontains='qu') |
         ~Q(author__icontains='qu'))
    )

    return render(request, 'bookmodule/lab8/task3.html', {
        'books': books
    })


# Lab 8 - Task 4
def lab8_task4(request):
    books = Book.objects.all().order_by('title')

    return render(request, 'bookmodule/lab8/task4.html', {
        'books': books
    })


# Lab 8 - Task 5
def lab8_task5(request):
    stats = Book.objects.aggregate(
        total_books=Count('id'),
        total_price=Sum('price'),
        average_price=Avg('price'),
        max_price=Max('price'),
        min_price=Min('price')
    )

    return render(request, 'bookmodule/lab8/task5.html', {
        'stats': stats
    })

# Lab 8 - Task 7
def lab8_task7(request):

    cities = Address.objects.values('city').annotate(
        student_count=Count('student')
    ).order_by('city')

    return render(request, 'bookmodule/lab8/task7.html', {
        'cities': cities
    })
# Lab 9 - Task 1
def lab9_task1(request):

    total = Book.objects.aggregate(
        total=Sum('quantity')
    )['total'] or 0

    books = Book.objects.annotate(
        availability=ExpressionWrapper(
            F('quantity') * 100.0 / (total or 1),
            output_field=FloatField()
        )
    )

    return render(
        request,
        'bookmodule/lab9/task1.html',
        {'books': books, 'total': total}
    )


# Lab 9 - Task 2
def lab9_task2(request):

    publishers = Publisher.objects.annotate(
        total_stock=Coalesce(Sum('book__quantity'), 0)
    )

    return render(
        request,
        'bookmodule/lab9/task2.html',
        {'publishers': publishers}
    )


# Lab 9 - Task 3
def lab9_task3(request):

    oldest = Book.objects.filter(
        publisher=OuterRef('pk')
    ).order_by('pubdate', 'pk')

    publishers = Publisher.objects.annotate(
        oldest_title=Subquery(
            oldest.values('title')[:1]
        ),
        oldest_date=Min('book__pubdate')
    )

    return render(
        request,
        'bookmodule/lab9/task3.html',
        {'publishers': publishers}
    )


# Lab 9 - Task 4
def lab9_task4(request):

    publishers = Publisher.objects.annotate(
        avg_price=Avg('book__price'),
        min_price=Min('book__price'),
        max_price=Max('book__price')
    )

    return render(
        request,
        'bookmodule/lab9/task4.html',
        {'publishers': publishers}
    )


# Lab 9 - Task 5
def lab9_task5(request):

    publishers = Publisher.objects.annotate(
        high_count=Count(
            'book',
            filter=Q(book__rating__gte=4)
        )
    ).prefetch_related(
        Prefetch(
            'book_set',
            queryset=Book.objects.filter(
                rating__gte=4
            ),
            to_attr='high_books'
        )
    )

    return render(
        request,
        'bookmodule/lab9/task5.html',
        {'publishers': publishers}
    )


# Lab 9 - Task 6
def lab9_task6(request):

    publishers = Publisher.objects.annotate(
        book_count=Count(
            'book',
            filter=Q(
                book__price__gt=50,
                book__quantity__lt=5,
                book__quantity__gte=1
            )
        )
    )

    return render(
        request,
        'bookmodule/lab9/task6.html',
        {'publishers': publishers}
    )

# Lab 10 - Part 1

def lab9_part1_listbooks(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/crud_list.html', {
        'books': books,
        'part': 1
    })


def lab9_part1_addbook(request):
    if request.method == 'POST':
        Book.objects.create(
            title=request.POST['title'],
            author=request.POST['author'],
            price=request.POST['price'],
            edition=request.POST['edition'],
            pubdate=timezone.now()
        )
        return redirect('part1_listbooks')

    return render(request, 'bookmodule/crud_manual.html')


def lab9_part1_editbook(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        book.title = request.POST['title']
        book.author = request.POST['author']
        book.price = request.POST['price']
        book.edition = request.POST['edition']
        book.save()

        return redirect('part1_listbooks')

    return render(request, 'bookmodule/crud_manual.html', {
        'book': book
    })


def lab9_part1_deletebook(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        book.delete()

    return redirect('part1_listbooks')


# Lab 10 - Part 2

def lab9_part2_listbooks(request):
    books = Book.objects.all()
    return render(request, 'bookmodule/crud_list.html', {
        'books': books,
        'part': 2
    })


def lab9_part2_addbook(request):
    if request.method == 'POST':
        form = BookForm(request.POST)

        if form.is_valid():
            book = form.save(commit=False)
            book.pubdate = timezone.now()
            book.save()

            return redirect('part2_listbooks')
    else:
        form = BookForm()

    return render(request, 'bookmodule/crud_form.html', {
        'form': form
    })


def lab9_part2_editbook(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        form = BookForm(request.POST, instance=book)

        if form.is_valid():
            form.save()
            return redirect('part2_listbooks')
    else:
        form = BookForm(instance=book)

    return render(request, 'bookmodule/crud_form.html', {
        'form': form
    })


def lab9_part2_deletebook(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        book.delete()

    return redirect('part2_listbooks')