from django.urls import path
from . import views
path('simple/query', views.simple_query, name='simple_query'),
urlpatterns = [
    path('', views.index, name="books.index"),
    path('list_books/', views.list_books, name="books.list_books"),
    path('<int:bookId>/', views.viewbook, name="books.view_one_book"),
    path('aboutus/', views.aboutus, name="books.aboutus"),

    path('html5/links', views.html5_links, name='html5_links'),
    path('html5/text/formatting', views.html5_text_formatting, name='html5_text_formatting'),
    path('html5/listing', views.html5_listing, name='html5_listing'),
    path('html5/tables', views.html5_tables, name='html5_tables'),
    path('search', views.search, name='search'),
    path('simple/query', views.simple_query, name='simple_query'),
    path('complex/query', views.complex_query, name='complex_query'),
    
path('lab8/task1', views.lab8_task1, name='lab8_task1'),
path('lab8/task2', views.lab8_task2, name='lab8_task2'),
path('lab8/task3', views.lab8_task3, name='lab8_task3'),
path('lab8/task4', views.lab8_task4, name='lab8_task4'),
path('lab8/task5', views.lab8_task5, name='lab8_task5'),
path('lab8/task7', views.lab8_task7, name='lab8_task7'),
# Lab 9
path('lab9/task1', views.lab9_task1, name='lab9_task1'),
path('lab9/task2', views.lab9_task2, name='lab9_task2'),
path('lab9/task3', views.lab9_task3, name='lab9_task3'),
path('lab9/task4', views.lab9_task4, name='lab9_task4'),
path('lab9/task5', views.lab9_task5, name='lab9_task5'),
path('lab9/task6', views.lab9_task6, name='lab9_task6'),
# Lab 10 - Part 1

path('lab9_part1/listbooks', views.lab9_part1_listbooks, name='part1_listbooks'),
path('lab9_part1/addbook', views.lab9_part1_addbook, name='part1_addbook'),
path('lab9_part1/editbook/<int:id>', views.lab9_part1_editbook, name='part1_editbook'),
path('lab9_part1/deletebook/<int:id>', views.lab9_part1_deletebook, name='part1_deletebook'),

# Lab 10 - Part 2

path('lab9_part2/listbooks', views.lab9_part2_listbooks, name='part2_listbooks'),
path('lab9_part2/addbook', views.lab9_part2_addbook, name='part2_addbook'),
path('lab9_part2/editbook/<int:id>', views.lab9_part2_editbook, name='part2_editbook'),
path('lab9_part2/deletebook/<int:id>', views.lab9_part2_deletebook, name='part2_deletebook'),
]