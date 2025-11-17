from django.urls import path
from . import views

urlpatterns = [
    path('productapi/',views.ListcreateView.as_view()),
    path('productapi/<int:pk>/',views.RetrieveUpdateDestroyView.as_view())
]