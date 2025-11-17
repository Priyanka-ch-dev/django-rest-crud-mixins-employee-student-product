from django.urls import path
from . import views
urlpatterns = [
    path('studentapi/',views.Studentapi.as_view()),
    path('studentapi/<int:pk>/',views.Studentapi2.as_view()),
]