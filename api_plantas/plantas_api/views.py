from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from rest_framework.authentication import BasicAuthentication, SessionAuthentication

from .models import Planta
from .serializers import PlantaSerializer


class PlantaListApiView(APIView):
    """Endpoint 1: /plantas/api  ->  GET (listar) y POST (agregar)."""

    # Autenticación básica obligatoria (la de sesión solo sirve para la vista navegable de DRF)
    authentication_classes = [BasicAuthentication, SessionAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, *args, **kwargs):
        plantas = Planta.objects.all()
        serializer = PlantaSerializer(plantas, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request, *args, **kwargs):
        data = {
            'nombre': request.data.get('nombre'),
            'categoria': request.data.get('categoria', 'interior'),
            'descripcion': request.data.get('descripcion', ''),
            'precio': request.data.get('precio'),
            'stock': request.data.get('stock', 0),
            'disponible': request.data.get('disponible', True),
        }
        serializer = PlantaSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class PlantaDetailApiView(APIView):
    """Endpoint 2: /plantas/api/<id>/  ->  GET (ver uno), PUT (actualizar) y DELETE (eliminar)."""

    authentication_classes = [BasicAuthentication, SessionAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self, planta_id):
        try:
            return Planta.objects.get(id=planta_id)
        except Planta.DoesNotExist:
            return None

    def get(self, request, planta_id, *args, **kwargs):
        planta = self.get_object(planta_id)
        if not planta:
            return Response({'respuesta': 'No existe una planta con ese id'},
                            status=status.HTTP_404_NOT_FOUND)
        serializer = PlantaSerializer(planta)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, planta_id, *args, **kwargs):
        # Primero se busca: el PUT solo actualiza, nunca crea
        planta = self.get_object(planta_id)
        if not planta:
            return Response({'respuesta': 'No existe una planta con ese id'},
                            status=status.HTTP_404_NOT_FOUND)
        # Solo se toman los campos que vienen en el JSON (partial=True)
        campos = ['nombre', 'categoria', 'descripcion', 'precio', 'stock', 'disponible']
        data = {campo: request.data.get(campo) for campo in campos if campo in request.data}
        serializer = PlantaSerializer(instance=planta, data=data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, planta_id, *args, **kwargs):
        # No se puede eliminar algo que no existe
        planta = self.get_object(planta_id)
        if not planta:
            return Response({'respuesta': 'No existe una planta con ese id'},
                            status=status.HTTP_404_NOT_FOUND)
        planta.delete()
        return Response({'respuesta': 'Planta eliminada correctamente'},
                        status=status.HTTP_200_OK)
