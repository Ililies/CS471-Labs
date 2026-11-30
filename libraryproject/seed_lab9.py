from apps.bookmodule.models import Book, Publisher, Author
from datetime import date, datetime
from django.utils import timezone


# Publishers
p1, _ = Publisher.objects.get_or_create(
    name='Pearson',
    defaults={'location': 'London'}
)

p2, _ = Publisher.objects.get_or_create(
    name='OReilly',
    defaults={'location': 'California'}
)

p3, _ = Publisher.objects.get_or_create(
    name='Springer',
    defaults={'location': 'Berlin'}
)


# Authors
a1, _ = Author.objects.get_or_create(
    name='John Smith',
    defaults={'DOB': date(1980, 5, 10)}
)

a2, _ = Author.objects.get_or_create(
    name='Ahmed Ali',
    defaults={'DOB': date(1985, 3, 15)}
)

a3, _ = Author.objects.get_or_create(
    name='Sara Mohammed',
    defaults={'DOB': date(1990, 7, 20)}
)

a4, _ = Author.objects.get_or_create(
    name='David Brown',
    defaults={'DOB': date(1975, 9, 12)}
)


# Books
data = [
    ('Advanced Python', 120, 3, 2020, 5, p1, [a1, a2]),
    ('Django Fundamentals', 90, 7, 2022, 4, p1, [a2]),
    ('HTML Essentials', 40, 2, 2018, 3, p1, [a3]),

    ('Artificial Intelligence', 150, 4, 2021, 5, p2, [a1]),
    ('Database Design', 80, 1, 2019, 4, p2, [a4]),
    ('Java Programming', 60, 10, 2023, 3, p2, [a2]),

    ('Machine Learning', 200, 5, 2020, 5, p3, [a1, a4]),
    ('Computer Security', 110, 2, 2017, 4, p3, [a3]),
    ('Web Technologies', 45, 6, 2024, 2, p3, [a4]),
]


for title, price, quantity, year, rating, publisher, authors in data:

    book, _ = Book.objects.update_or_create(
        title=title,
        defaults={
            'author': authors[0].name,
            'price': price,
            'quantity': quantity,
            'pubdate': timezone.make_aware(
                datetime(year, 1, 1)
            ),
            'rating': rating,
            'publisher': publisher
        }
    )

    book.authors.set(authors)


print("Lab 9 data inserted successfully!")
print("Publishers:", Publisher.objects.count())
print("Authors:", Author.objects.count())
print("Books:", Book.objects.count())