from django.urls import path
from myproject.views import salom_ber
from .views import BookListApiView
from django.urls import path

urlpatterns = [
    path('salom_ber/',salom_ber),
path('books', BookListApiView.as_view(), name='books')
] 