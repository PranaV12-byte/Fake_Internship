from django.test import TestCase
from rest_framework.test import APIClient
from .models import User

class AccountsTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_register_login(self):
        r = self.client.post('/api/v1/auth/register/', {'email':'a@b.com','username':'abc','password':'Pass12345','role':'student'})
        self.assertEqual(r.status_code, 201)
        r2 = self.client.post('/api/v1/auth/login/', {'email':'a@b.com','password':'Pass12345'})
        self.assertEqual(r2.status_code, 200)

    def test_auth_required(self):
        r = self.client.get('/api/v1/auth/users/me/')
        self.assertEqual(r.status_code, 401)
