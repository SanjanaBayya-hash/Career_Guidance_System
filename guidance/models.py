from django.conf import settings
from django.db import models
class Career(models.Model):
 slug=models.SlugField(unique=True);title=models.CharField(max_length=120);category=models.CharField(max_length=80);description=models.TextField();skills=models.JSONField(default=list);technologies=models.JSONField(default=list);responsibilities=models.JSONField(default=list);growth=models.JSONField(default=list);keywords=models.TextField(blank=True);active=models.BooleanField(default=True)
 onet_code=models.CharField(max_length=24,blank=True);field=models.CharField(max_length=100,blank=True);education_band=models.PositiveSmallIntegerField(default=2);education_route=models.TextField(blank=True);entrance_exams=models.JSONField(default=list);licensure=models.JSONField(default=list);interests=models.JSONField(default=list);activities=models.JSONField(default=list);work_preferences=models.JSONField(default=list);projects=models.JSONField(default=list);resources=models.JSONField(default=list);source_url=models.URLField(blank=True);india_sources=models.JSONField(default=list)
 def __str__(self):return self.title
class Profile(models.Model):
 user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='profile');education=models.CharField(max_length=160,blank=True);education_level=models.CharField(max_length=30,blank=True);education_stream=models.CharField(max_length=100,blank=True);experience=models.CharField(max_length=80,blank=True);bio=models.TextField(blank=True);skills_description=models.TextField(blank=True);technical_skills=models.JSONField(default=list);soft_skills=models.JSONField(default=list);strengths=models.JSONField(default=list);interests=models.JSONField(default=list);preferred_activities=models.JSONField(default=list);work_preferences=models.JSONField(default=list);goals=models.TextField(blank=True);learning_style=models.CharField(max_length=80,blank=True);updated_at=models.DateTimeField(auto_now=True)
class Assessment(models.Model):
 user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='assessments');answers=models.JSONField(default=dict);completed=models.BooleanField(default=False);created_at=models.DateTimeField(auto_now_add=True);updated_at=models.DateTimeField(auto_now=True)
class SavedCareer(models.Model):
 user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE);career=models.ForeignKey(Career,on_delete=models.CASCADE);created_at=models.DateTimeField(auto_now_add=True)
 class Meta:unique_together=('user','career')
class CareerView(models.Model):user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE);career=models.ForeignKey(Career,on_delete=models.CASCADE);viewed_at=models.DateTimeField(auto_now=True)
class RoadmapProgress(models.Model):
 user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE);career=models.ForeignKey(Career,on_delete=models.CASCADE);item_id=models.CharField(max_length=120);done=models.BooleanField(default=False);updated_at=models.DateTimeField(auto_now=True)
 class Meta:unique_together=('user','career','item_id')
