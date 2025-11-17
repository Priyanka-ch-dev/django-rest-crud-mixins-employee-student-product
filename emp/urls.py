# from django.urls import path
# from emp import views

# urlpatterns = [
#     path("api/",views.employee_apiview),  
#     path("api/<int:pk>/",views.employee_apiview), 
# ]

from django.urls import path
from emp import views
# from rest_framework import api_view
from rest_framework.decorators import api_view



urlpatterns = [
    # path("api/",views.employee_apiview),  
    # path("api/<int:pk>/",views.employee_apiview), 
   path("employeeapi/",views.EmployeeAPIView.as_view()),
    path("employeeapi/<int:pk>/",views.EmployeeAPIView.as_view()),
]