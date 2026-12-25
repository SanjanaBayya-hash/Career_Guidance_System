from django.core.management import call_command
from django.test import TestCase
from django.core.files.uploadedfile import SimpleUploadedFile
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from .models import Career,Profile
from .recommendation import recommend
from .skill_gap import analyze

SAMPLE_PROFILES={
 'nursing':({'education_level':'undergraduate','education_stream':'health','technical_skills':['nursing','patient care'],'interests':['helping patients','clinical care','health'],'preferred_activities':['people-facing','team']},'Registered Nurse'),
 'commerce':({'education_level':'school_12','education_stream':'commerce','technical_skills':['accounting','bookkeeping'],'interests':['accounting','audit','finance'],'preferred_activities':['structured','independent']},'Accountant and Auditor'),
 'law':({'education_level':'undergraduate','education_stream':'arts or humanities','technical_skills':['legal research','writing'],'interests':['justice','advocacy','law'],'preferred_activities':['research','people-facing']},'Lawyer'),
 'design':({'education_level':'school_12','education_stream':'arts or humanities','technical_skills':['visual design','drawing'],'interests':['graphic design','visual storytelling','creative'],'preferred_activities':['creative','independent']},'Graphic Designer'),
 'mechanical':({'education_level':'diploma','education_stream':'vocational or ITI','technical_skills':['mechanical design','machines'],'interests':['mechanical engineering','product design','machines'],'preferred_activities':['hands-on','team']},'Mechanical Engineer'),
 'agriculture':({'education_level':'undergraduate','education_stream':'agriculture','technical_skills':['soil','plants'],'interests':['farming','soil','plants','crops'],'preferred_activities':['field','hands-on']},'Soil and Plant Scientist'),
 'IT':({'education_level':'undergraduate','education_stream':'science','technical_skills':['programming','software'],'interests':['software','coding','technology'],'preferred_activities':['independent','research']},'Software Developer')}

class CareerApiTests(TestCase):
 @classmethod
 def setUpTestData(cls):call_command('seed_careers',verbosity=0)
 def setUp(self):self.client=APIClient();self.career=Career.objects.get(slug='software-developer')
 def test_directory_contains_multiple_fields(self):
  response=self.client.get('/api/careers/');fields={x['field'] for x in response.data};self.assertGreaterEqual(len(response.data),60);self.assertIn('Medicine & Health',fields);self.assertIn('Skilled Trades & Technical Work',fields);self.assertIn('Agriculture & Environment',fields)
 def test_registration_and_session(self):
  token=self.client.get('/api/csrf/').data['csrfToken'];response=self.client.post('/api/auth/register/',{'email':'new@example.com','password':'Xy!very-secure-1234'},format='json',HTTP_X_CSRFTOKEN=token);self.assertEqual(response.status_code,201);self.assertEqual(self.client.get('/api/auth/me/').status_code,200)
 def test_profiles_get_relevant_cross_field_recommendations(self):
  careers=list(Career.objects.filter(active=True))
  for label,(profile,expected) in SAMPLE_PROFILES.items():
   with self.subTest(profile=label):
    response=recommend(profile,careers);self.assertFalse(response['insufficient_information']);self.assertLessEqual(len(response['results']),5);self.assertIn(expected,[x['career'].title for x in response['results']]);self.assertIn('not hiring probabilities',response['score_note']);self.assertTrue(all(0<=x['score']<=100 for x in response['results']))
 def test_unclear_profile_asks_for_more_information(self):
  response=recommend({'education_level':'school_12','education_stream':'other'},list(Career.objects.filter(active=True)));self.assertTrue(response['insufficient_information']);self.assertEqual(response['results'],[]);self.assertTrue(response['follow_up_questions'])
 def test_recommendation_api_returns_score_evidence_and_limits(self):
  user=User.objects.create_user('profile-user',password='example-password');profile=Profile.objects.create(user=user,education_level='diploma',education_stream='vocational or ITI',interests=['repairing machines','mechanical engineering'],technical_skills=['machine design'],preferred_activities=['hands-on','team']);self.client.force_authenticate(user);response=self.client.get('/api/recommendations/');self.assertEqual(response.status_code,200);self.assertLessEqual(len(response.data['results']),5);self.assertIn('35%',response.data['score_note']);self.assertIn('not hiring probabilities',response.data['score_note']);self.assertIn('score_breakdown',response.data['results'][0]);self.assertTrue(response.data['results'][0]['label'] in {'Strong','Moderate','Exploratory'})
 def test_interest_can_shortlist_beyond_education_stream(self):
  profile={'education_level':'school_12','education_stream':'commerce','interests':['patient care','biology'],'preferred_activities':['helping people']};response=recommend(profile,list(Career.objects.filter(active=True)));self.assertIn('Medicine & Health',response['shortlisted_fields']);self.assertTrue(any(x['career'].title=='Registered Nurse' for x in response['results']))
 def test_resume_requires_authentication(self):self.assertEqual(self.client.post('/api/resume/').status_code,403)
 def test_resume_extracts_synonyms_without_storing_file(self):
  user=User.objects.create_user('resume-user',password='example-password');self.client.force_authenticate(user);upload=SimpleUploadedFile('skills.txt',b'Bookkeeping and patient care experience',content_type='text/plain');response=self.client.post('/api/resume/',{'file':upload},format='multipart');self.assertEqual(response.status_code,200);self.assertIn('accounting',response.data['skills']);self.assertIn('patient care',response.data['skills']);self.assertFalse(response.data['stored'])
 def test_assistant_links_dataset_roles(self):
  user=User.objects.create_user('assistant-user',password='example-password');self.client.force_authenticate(user);response=self.client.post('/api/assistant/',{'question':'How can I become a nurse?'});self.assertEqual(response.status_code,200);self.assertTrue(response.data['careers']);self.assertTrue(all(x.get('slug') for x in response.data['careers']))
 def test_skill_gap_reports_priorities_and_official_resources(self):
  career=Career.objects.get(slug='registered-nurse');result=analyze(career,['nursing']);self.assertEqual(result[0]['status'],'acquired');self.assertTrue(all(x['priority'] in {'low','medium','high'} for x in result));self.assertTrue(result[1]['resource']['url'].startswith('https://'))
 def test_roadmap_progress_persists_for_any_catalogue_role(self):
  user=User.objects.create_user('sam',password='example-password');self.client.force_authenticate(user);career=Career.objects.get(slug='chef-and-head-cook');response=self.client.put('/api/roadmap/progress/',{'career':career.slug,'item_id':'phase-1-0','done':True},format='json');self.assertEqual(response.status_code,200);roadmap=self.client.get(f'/api/careers/{career.slug}/roadmap/');self.assertTrue(roadmap.data[0]['items'][0]['done'])
