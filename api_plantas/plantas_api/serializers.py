from rest_framework import serializers
from .models import Planta


class PlantaSerializer(serializers.ModelSerializer):
    """Convierte objetos Planta a JSON y valida el JSON que llega en POST y PUT."""

    class Meta:
        model = Planta
        # Campos uno por uno (no '__all__'), como se vio en clase
        fields = ['id', 'nombre', 'categoria', 'descripcion', 'precio', 'stock',
                  'disponible', 'creado', 'actualizado']
        read_only_fields = ['id', 'creado', 'actualizado']

    def validate_nombre(self, value):
        value = value.strip()
        if len(value) < 3:
            raise serializers.ValidationError('El nombre debe tener al menos 3 caracteres.')
        return value

    def validate_precio(self, value):
        if value <= 0:
            raise serializers.ValidationError('El precio debe ser mayor a 0.')
        return value
