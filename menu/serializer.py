from rest_framework import serializers
from .models import Dish
import os

class DishSerializer(serializers.ModelSerializer):
    class Meta:
        model = Dish
        fields = '__all__'
    
    def update(self, instance, validated_data):
        # Guardar referencia a la imagen anterior antes de actualizar
        old_image = instance.image
        
        # Actualizar la instancia
        instance = super().update(instance, validated_data)
        
        # Si se está actualizando la imagen y había una imagen anterior
        if 'image' in validated_data and old_image:
            # Eliminar el archivo físico de la imagen anterior
            if os.path.isfile(old_image.path):
                os.remove(old_image.path)
        
        return instance