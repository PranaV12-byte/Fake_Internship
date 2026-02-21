from django.test import TestCase
from rest_framework.test import APIClient
from accounts.models import User
from .services.text_analyzer import analyze_text
from .services.score_calculator import calculate_trust_score

class ScannerTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='u1', email='u@u.com', password='Pass12345')

    def test_text_analyzer(self):
        s = analyze_text('Pay ₹2500 fee now!')
        self.assertTrue(s['has_fee_mention'])

    def test_score(self):
        score, verdict = calculate_trust_score({'domain_age_days': 5, 'has_ssl': False}, {'has_fee_mention': True, 'has_urgency_language': True, 'has_guarantee_language': False}, 0.9)
        self.assertLessEqual(score, 30)
        self.assertEqual(verdict, 'dangerous')

    def test_scan_api(self):
        r = self.client.post('/api/v1/scan/', {'input_type':'text','input_value':'Pay fee now'})
        self.assertEqual(r.status_code, 200)
