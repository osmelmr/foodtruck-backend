from django.urls import path
from .views import CreateDish, DeleteDish, DetailDish, UpdateDish, ListDish


urlpatterns = [
    path('create/dish/', CreateDish.as_view()),
    path('delete/dish/<int:pk>/', DeleteDish.as_view()),
    path('update/dish/<int:pk>/', UpdateDish.as_view()),
    path('list/dish/', ListDish.as_view()),
    path('detail/dish/<int:pk>/', DetailDish.as_view()),
]