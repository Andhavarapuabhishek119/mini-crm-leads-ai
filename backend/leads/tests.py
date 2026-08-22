from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase
from .models import Lead

class LeadApiTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user("demo", password="demo12345")
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {Token.objects.create(user=self.user).key}")
    def test_create_and_filter_lead(self):
        response = self.client.post("/api/leads/", {"name":"Ada", "email":"ada@example.com", "source":"website", "status":"qualified"}, format="json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(self.client.get("/api/leads/?status=qualified").data[0]["name"], "Ada")
    def test_ai_requires_notes(self):
        lead = Lead.objects.create(name="Ada", email="ada@example.com", source="website")
        self.assertEqual(self.client.post(f"/api/leads/{lead.id}/ai-summary/").status_code, 400)
