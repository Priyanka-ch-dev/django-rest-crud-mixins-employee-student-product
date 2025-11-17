# Django REST CRUD APIs – Employee, Student & Product

A comprehensive **Django REST Framework (DRF)** project demonstrating CRUD operations for **Employee**, **Student**, and **Product** modules using multiple DRF approaches, progressing from basic to advanced. The project implements **Employee APIs** using `APIView` for full manual CRUD handling, **Student APIs** using `GenericAPIView` with Mixins for reusable and modular code, and **Product APIs** using predefined generic views like `ListCreateAPIView` and `RetrieveUpdateDestroyAPIView`. All APIs are fully compatible with the **DRF Browsable API** and can also be tested with **Postman**.


## Features

- **Employee API**: CRUD with APIView (manual GET, POST, PUT, PATCH, DELETE)
- **Student API**: CRUD with GenericAPIView + Mixins (`ListModelMixin`, `CreateModelMixin`, `RetrieveModelMixin`, `UpdateModelMixin`, `DestroyModelMixin`)
- **Product API**: CRUD with Predefined Generic Views (`ListCreateAPIView`, `RetrieveUpdateDestroyAPIView`)
- Fully functional REST APIs
- Compatible with **DRF Browsable API** and **Postman**

---

## Tech Stack

- Python 3.x  
- Django  
- Django REST Framework (DRF)  
- SQLite3  

---

## Project Structure
project_root/
│── emp/
│ ├── models.py
│ ├── serializers.py
│ ├── views.py # APIView implementation
│ ├── urls.py
│── student/
│ ├── models.py
│ ├── serializers.py
│ ├── views.py # GenericAPIView + Mixins
│ ├── urls.py
│── product/
│ ├── models.py
│ ├── serializers.py
│ ├── views.py # Predefined Generic Views
│ ├── urls.py
│── project/
│ ├── settings.py
│ ├── urls.py
│── db.sqlite3
│── manage.py
│── README.md
│── .gitignore

