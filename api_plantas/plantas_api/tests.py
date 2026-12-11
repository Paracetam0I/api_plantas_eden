from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Planta


class PlantaApiTests(APITestCase):
    def setUp(self):
        User.objects.create_user('tester', password='clave-de-prueba')
        self.planta = Planta.objects.create(nombre='Monstera', categoria='interior', precio=18990, stock=5)
        self.lista = '/plantas/api'
        self.detalle = f'/plantas/api/{self.planta.id}/'

    def autenticar(self):
        self.client.credentials(HTTP_AUTHORIZATION='Basic dGVzdGVyOmNsYXZlLWRlLXBydWViYQ==')  # tester:clave-de-prueba

    def test_sin_autenticacion_responde_401(self):
        for metodo, url in [('get', self.lista), ('post', self.lista), ('get', self.detalle),
                            ('put', self.detalle), ('delete', self.detalle)]:
            self.assertEqual(getattr(self.client, metodo)(url).status_code, status.HTTP_401_UNAUTHORIZED)

    def test_get_lista(self):
        self.autenticar()
        r = self.client.get(self.lista)
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()[0]['nombre'], 'Monstera')

    def test_post_crea_y_valida(self):
        self.autenticar()
        r = self.client.post(self.lista, {'nombre': 'Lavanda', 'categoria': 'exterior', 'precio': 5990}, format='json')
        self.assertEqual(r.status_code, 201)
        r = self.client.post(self.lista, {'nombre': 'La', 'precio': 0}, format='json')
        self.assertEqual(r.status_code, 400)
        self.assertIn('precio', r.json())

    def test_get_put_delete_detalle(self):
        self.autenticar()
        self.assertEqual(self.client.get(self.detalle).status_code, 200)
        r = self.client.put(self.detalle, {'precio': 15990}, format='json')
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()['precio'], 15990)
        self.assertEqual(r.json()['nombre'], 'Monstera')
        self.assertEqual(self.client.delete(self.detalle).status_code, 200)
        self.assertFalse(Planta.objects.exists())

    def test_id_inexistente_responde_404(self):
        self.autenticar()
        for metodo in ('get', 'put', 'delete'):
            self.assertEqual(getattr(self.client, metodo)('/plantas/api/999/').status_code, 404)
