from django.test import TestCase
from rest_framework.test import APIClient
from accounts.models import User
from .models import CommunityReport

class CommunityTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='u1', email='u@u.com', password='Pass12345')
        token = self.client.post('/api/v1/auth/login/', {'email':'u@u.com','password':'Pass12345'}).data['token']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')

    def test_create_report(self):
        r = self.client.post('/api/v1/reports/', {'reported_org_name':'Org','description':'Desc','category':'scholarship'})
        self.assertEqual(r.status_code, 201)

    def test_vote(self):
        report = CommunityReport.objects.create(reporter=self.user, reported_org_name='x', description='y', category='job')
        r = self.client.post(f'/api/v1/reports/{report.id}/vote/', {'vote_type':'upvote'})
        self.assertEqual(r.status_code, 200)
