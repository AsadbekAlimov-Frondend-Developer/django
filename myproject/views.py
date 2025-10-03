from django.shortcuts import render
from django.http import HttpResponse
from rest_framework.generics import ListAPIView
# Create your views here.

def salom_ber(request):
    return HttpResponse('salom hammaga')

from .serializers import bookserializers
from .models import books


class BookListApiView(ListAPIView):
    """it's about book view"""
    queryset = books.objects.all()
    serializer_class = bookserializers