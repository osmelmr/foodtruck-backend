from rest_framework import generics, permissions
from .models import Dish
from .serializer import DishSerializer

# Create your views here.
class CreateDish(generics.CreateAPIView):
    queryset = Dish.objects.all()
    serializer_class = DishSerializer
    permission_classes = [permissions.IsAuthenticated] 

class ListDish(generics.ListAPIView):
    queryset = Dish.objects.all()
    serializer_class = DishSerializer
    permission_classes = [permissions.AllowAny]

class DetailDish(generics.RetrieveAPIView):
    queryset = Dish.objects.all()
    serializer_class = DishSerializer
    permission_classes = [permissions.AllowAny]

class UpdateDish(generics.UpdateAPIView):
    queryset = Dish.objects.all()
    serializer_class = DishSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_update(self, instance):
        # Esto llamará a tu método delete() personalizado del modelo
        instance.delete()

class DeleteDish(generics.DestroyAPIView):
    queryset = Dish.objects.all()
    serializer_class = DishSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def perform_destroy(self, instance):
        # Esto llamará a tu método delete() personalizado del modelo
        instance.delete()