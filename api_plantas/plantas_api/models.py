from django.db import models


class Planta(models.Model):
    """Producto del catálogo de Plantas Edén que expone la API."""

    CATEGORIAS = [
        ('interior', 'Planta de interior'),
        ('exterior', 'Planta de exterior'),
        ('maceta', 'Maceta'),
        ('semilla', 'Semilla de temporada'),
    ]

    nombre = models.CharField(max_length=100)
    categoria = models.CharField(max_length=20, choices=CATEGORIAS, default='interior')
    descripcion = models.TextField(blank=True)
    precio = models.PositiveIntegerField(help_text='Precio en pesos chilenos')
    stock = models.PositiveIntegerField(default=0)
    disponible = models.BooleanField(default=True)
    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['categoria', 'nombre']

    def __str__(self):
        return self.nombre
