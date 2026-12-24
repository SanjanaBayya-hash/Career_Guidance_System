from django.conf import settings
from django.db import models
class Career(models.Model):
 slug=models.SlugField(unique=True);title=models.CharField(max_length=120);category=models.CharField(max_length=80);description=models.TextField();skills=models.JSONField(default=list);technologies=models.JSONField(default=list);responsibilities=models.JSONField(default=list);growth=models.JSONField(default=list);keywords=models.TextField(blank=True)
 def __str__(self):return self.title
class Profile(models.Model):
 user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='profile');education=models.CharField(max_length=160,blank=True);experience=models.CharField(max_length=80,blank=True);bio=models.TextField(blank=True);technical_skills=models.JSONField(default=list);soft_skills=models.JSONField(default=list);interests=models.JSONField(default=list);goals=models.TextField(blank=True);learning_style=models.CharField(max_length=80,blank=True);updated_at=models.DateTimeField(auto_now=True)
class Assessment(models.Model):
 user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='assessments');answers=models.JSONField(default=dict);completed=models.BooleanField(default=False);created_at=models.DateTimeField(auto_now_add=True);updated_at=models.DateTimeField(auto_now=True)
class SavedCareer(models.Model):
 user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE);career=models.ForeignKey(Career,on_delete=models.CASCADE);created_at=models.DateTimeField(auto_now_add=True)
 class Meta:unique_together=('user','career')
class CareerView(models.Model):user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE);career=models.ForeignKey(Career,on_delete=models.CASCADE);viewed_at=models.DateTimeField(auto_now=True)
class RoadmapProgress(models.Model):
 user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE);career=models.ForeignKey(Career,on_delete=models.CASCADE);item_id=models.CharField(max_length=120);done=models.BooleanField(default=False);updated_at=models.DateTimeField(auto_now=True)
 class Meta:unique_together=('user','career','item_id')
