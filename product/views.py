from django.shortcuts import render
from .serializers import ProductSerializer

# Create your views here.
from .models import Product

from rest_framework.generics import (ListAPIView,CreateAPIView,RetrieveAPIView,UpdateAPIView,
                                DestroyAPIView,ListCreateAPIView,RetrieveUpdateDestroyAPIView)

class ListcreateView(ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class RetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    queryset=Product.objects.all()
    serializer_class=ProductSerializer