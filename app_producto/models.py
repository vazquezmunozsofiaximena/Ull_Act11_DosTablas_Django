from django.db import models

class Producto(models.Model):
    nombre = models.CharField(max_length=100, help_text="Nombre del producto")
    descripcion = models.TextField(help_text="Descripción del producto")
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField()
    marca = models.CharField(max_length=100, help_text="Marca del producto")
    imagen = models.ImageField(upload_to='img_productos/', blank=True, null=True)

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"

class Categoria(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    activo = models.BooleanField(default=True)
    tipo=models.CharField(max_length=50, choices=[('Especial', 'Especial'), ('Normal', 'Normal')], default='Normal')
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='categorias')

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"
