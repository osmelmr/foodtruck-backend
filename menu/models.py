from django.db import models
import os

# Create your models here.
class Dish(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='menu/',blank=True, null=True)

    def delete(self, *args, **kwargs):
        # Eliminar el archivo físico primero
        if self.image:
            if os.path.isfile(self.image.path):
                os.remove(self.image.path)
        
        # Luego llamar al método delete del superclass
        super().delete(*args, **kwargs)