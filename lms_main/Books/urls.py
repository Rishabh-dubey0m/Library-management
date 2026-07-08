from django.urls import path
from Books import views

app_name= "books"


urlpatterns=[
    path('',views.home,name='home'),
    path('books/',views.books,name='books')
]