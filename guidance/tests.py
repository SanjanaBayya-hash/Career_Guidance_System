from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from .models import Career,Profile
from .recommendation import recommend
from .skill_gap import analyze
class CareerApiTests(TestCase):
 def setUp(self):self.client=APIClient();self.career=Career.objects.create(slug='backend-developer',title='Backend Developer',category='Software',description='Build Python APIs',skills=['Python','API design'],technologies=['Django'],responsibilities=['Build APIs'],growth=['Staff Engineer'],keywords='server backend')
 def test_directory_is_public(self):self.assertEqual(self.client.get('/api/careers/').status_code,200)
 def test_registration_and_session(self):
  token=self.client.get('/api/csrf/').data['csrfToken'];r=self.client.post('/api/auth/register/',{'email':'new@example.com','password':'Xy!very-secure-1234'},format='json',HTTP_X_CSRFTOKEN=token);self.assertEqual(r.status_code,201);self.assertEqual(self.client.get('/api/auth/me/').status_code,200)
 def test_profile_drives_recommendation(self):
  user=User.objects.create_user('ada',email='ada@example.com',password='test-password');self.client.force_authenticate(user);Profile.objects.create(user=user,technical_skills=['Python','API design'],interests=['backend server APIs']);r=self.client.get('/api/recommendations/');self.assertEqual(r.status_code,200);self.assertEqual(r.data[0]['career']['slug'],'backend-developer')
 def test_resume_requires_auth(self):self.assertEqual(self.client.post('/api/resume/').status_code,403)
 def test_skill_gap_includes_priorities_and_resources(self):
  result=analyze(self.career,['Python']);self.assertEqual(result[0]['status'],'acquired');self.assertEqual(result[1]['status'],'missing');self.assertEqual(result[1]['priority'],'high');self.assertTrue(result[1]['resource'].startswith('https://'))
 def test_roadmap_progress_is_persisted(self):
  user=User.objects.create_user('sam',password='example-password');self.client.force_authenticate(user);r=self.client.put('/api/roadmap/progress/',{'career':self.career.slug,'item_id':'phase-1-0','done':True},format='json');self.assertEqual(r.status_code,200);self.assertTrue(r.data['done']);roadmap=self.client.get(f'/api/careers/{self.career.slug}/roadmap/');self.assertTrue(roadmap.data[0]['items'][0]['done'])
