from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Career,Profile,Assessment,SavedCareer,RoadmapProgress
class UserSerializer(serializers.ModelSerializer):
 class Meta:model=User;fields=['id','username','email','first_name','last_name']
class ProfileSerializer(serializers.ModelSerializer):
 class Meta:model=Profile;exclude=['user']
class CareerSerializer(serializers.ModelSerializer):
 class Meta:model=Career;fields='__all__'
class AssessmentSerializer(serializers.ModelSerializer):
 class Meta:model=Assessment;fields=['id','answers','completed','created_at','updated_at'];read_only_fields=['id','created_at','updated_at']
class RoadmapProgressSerializer(serializers.ModelSerializer):
 class Meta:model=RoadmapProgress;fields=['career','item_id','done'];validators=[]
class SavedCareerSerializer(serializers.ModelSerializer):
 career=CareerSerializer(read_only=True)
 class Meta:model=SavedCareer;fields=['id','career','created_at']
