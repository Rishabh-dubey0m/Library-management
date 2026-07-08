from django.urls import path
from notice_board import views

app_name = "notice"

urlpatterns=[
    path('',views.notice,name='notice'),
]