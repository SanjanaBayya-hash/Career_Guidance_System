import io,re
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.middleware.csrf import get_token
from django.conf import settings
from django.core.mail import send_mail
from django.utils.http import urlsafe_base64_encode,urlsafe_base64_decode
from django.utils.encoding import force_bytes,force_str
from django.contrib.auth.tokens import default_token_generator
from rest_framework.decorators import api_view,permission_classes,parser_classes
from rest_framework.permissions import AllowAny,IsAuthenticated
from rest_framework.parsers import MultiPartParser,FormParser
from rest_framework.response import Response
from rest_framework import status
from .models import Career,Profile,Assessment,SavedCareer,CareerView,RoadmapProgress
from .serializers import UserSerializer,ProfileSerializer,CareerSerializer,AssessmentSerializer,SavedCareerSerializer
from .recommendation import recommend
from .skill_gap import analyze
from .roadmap import build
@api_view(['GET'])
@permission_classes([AllowAny])
def csrf(request):return Response({'csrfToken':get_token(request)})
@api_view(['GET'])
def me(request):
 if not request.user.is_authenticated:return Response({'user':None,'profile':None})
 profile,_=Profile.objects.get_or_create(user=request.user);return Response({'user':UserSerializer(request.user).data,'profile':ProfileSerializer(profile).data})
@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
 data=request.data;email=data.get('email','').strip().lower();password=data.get('password','')
 if not email or User.objects.filter(email__iexact=email).exists():return Response({'email':'Enter a valid, unused email.'},status=400)
 username=email.split('@')[0]
 while User.objects.filter(username=username).exists():username=f'{username[:25]}{User.objects.count()}'
 try:validate_password(password)
 except ValidationError as e:return Response({'password':e.messages},status=400)
 user=User.objects.create_user(username=username,email=email,password=password,first_name=data.get('first_name',''));Profile.objects.create(user=user);login(request,user);return Response({'user':UserSerializer(user).data},status=201)
@api_view(['POST'])
@permission_classes([AllowAny])
def sign_in(request):
 user=authenticate(request,username=request.data.get('email',''),password=request.data.get('password',''))
 if not user:
  try:user=authenticate(request,username=User.objects.get(email__iexact=request.data.get('email','')).username,password=request.data.get('password',''))
  except User.DoesNotExist:user=None
 if not user:return Response({'detail':'Email or password is incorrect.'},status=400)
 login(request,user);return Response({'user':UserSerializer(user).data})
@api_view(['POST'])
def sign_out(request):logout(request);return Response(status=204)
@api_view(['PATCH'])
def profile(request):
 p,_=Profile.objects.get_or_create(user=request.user);ser=ProfileSerializer(p,data=request.data,partial=True);ser.is_valid(raise_exception=True);ser.save();return Response(ser.data)
@api_view(['GET'])
@permission_classes([AllowAny])
def careers(request):
 qs=Career.objects.filter(active=True);q=request.query_params.get('q','');category=request.query_params.get('category','')
 if q:qs=qs.filter(title__icontains=q)|qs.filter(description__icontains=q)|qs.filter(keywords__icontains=q)
 if category:qs=qs.filter(category__iexact=category)
 return Response(CareerSerializer(qs.order_by('title'),many=True).data)
@api_view(['GET'])
@permission_classes([AllowAny])
def career_detail(request,slug):
 try:c=Career.objects.get(slug=slug)
 except Career.DoesNotExist:return Response({'detail':'Career not found.'},status=404)
 if request.user.is_authenticated:CareerView.objects.update_or_create(user=request.user,career=c)
 return Response(CareerSerializer(c).data)
@api_view(['GET','POST'])
def assessment(request):
 if request.method=='GET':return Response(AssessmentSerializer(request.user.assessments.order_by('-updated_at')[:10],many=True).data)
 a=Assessment.objects.create(user=request.user);return Response(AssessmentSerializer(a).data,status=201)
@api_view(['GET','PATCH'])
def assessment_detail(request,pk):
 try:a=Assessment.objects.get(pk=pk,user=request.user)
 except Assessment.DoesNotExist:return Response(status=404)
 if request.method=='GET':return Response(AssessmentSerializer(a).data)
 ser=AssessmentSerializer(a,data=request.data,partial=True);ser.is_valid(raise_exception=True);ser.save();answers=ser.data['answers'];p,_=Profile.objects.get_or_create(user=request.user)
 for key in ['education','education_level','education_stream','experience','bio','skills_description','technical_skills','soft_skills','strengths','interests','preferred_activities','work_preferences','goals','learning_style']:
  if key in answers:
   value=answers[key]
   if key in ['technical_skills','soft_skills','strengths','interests','preferred_activities','work_preferences'] and isinstance(value,str):value=[x.strip() for x in value.split(',') if x.strip()]
   setattr(p,key,value)
 p.save();return Response(ser.data)
@api_view(['GET'])
def recommendations(request):
 p,_=Profile.objects.get_or_create(user=request.user)
 profile={k:getattr(p,k) for k in ['education','education_level','education_stream','experience','bio','skills_description','technical_skills','soft_skills','strengths','interests','preferred_activities','work_preferences','goals']}
 result=recommend(profile,list(Career.objects.filter(active=True)))
 result['results']=[{**x,'career':CareerSerializer(x['career']).data} for x in result['results']]
 return Response(result)
@api_view(['GET'])
def skill_gap(request,slug):
 c=Career.objects.filter(slug=slug).first()
 if not c:return Response(status=404)
 p,_=Profile.objects.get_or_create(user=request.user);return Response(analyze(c,p.technical_skills+p.soft_skills+p.strengths,p.skills_description+' '+p.bio))
@api_view(['GET'])
def roadmap(request,slug):
 c=Career.objects.filter(slug=slug).first()
 if not c:return Response(status=404)
 phases=build(c);progress={p.item_id:p.done for p in RoadmapProgress.objects.filter(user=request.user,career=c)}
 for phase in phases:
  for i,topic in enumerate(phase['topics']):phase['items']=[{'id':f"{phase['id']}-{j}",'label':f'Learn {skill}','done':progress.get(f"{phase['id']}-{j}",False)} for j,skill in enumerate(phase['topics'])];break
 return Response(phases)
@api_view(['PUT'])
def roadmap_progress(request):
 c=Career.objects.filter(slug=request.data.get('career')).first()
 if not c:return Response({'career':'Unknown career.'},status=400)
 p,_=RoadmapProgress.objects.update_or_create(user=request.user,career=c,item_id=request.data.get('item_id'),defaults={'done':bool(request.data.get('done'))});return Response({'done':p.done})
@api_view(['GET','POST','DELETE'])
def saved(request,slug=None):
 if request.method=='GET':return Response(SavedCareerSerializer(SavedCareer.objects.filter(user=request.user).select_related('career'),many=True).data)
 c=Career.objects.filter(slug=slug or request.data.get('slug')).first()
 if not c:return Response(status=404)
 if request.method=='DELETE':SavedCareer.objects.filter(user=request.user,career=c).delete();return Response(status=204)
 SavedCareer.objects.get_or_create(user=request.user,career=c);return Response(status=201)
@api_view(['GET'])
def dashboard(request):
 p,_=Profile.objects.get_or_create(user=request.user);views=CareerView.objects.filter(user=request.user).select_related('career').order_by('-viewed_at')[:5];assess=request.user.assessments.order_by('-updated_at')[:10]
 done=RoadmapProgress.objects.filter(user=request.user,done=True).count();owned=set(x.lower() for x in p.technical_skills+p.soft_skills); careers=list(Career.objects.filter(active=True));skill_total=sum(len(c.skills) for c in careers);skill_coverage=round(100*sum(1 for c in careers for s in c.skills if s.lower() in owned)/max(skill_total,1));roadmap_score=min(100,done*10);readiness=round(.7*skill_coverage+.3*roadmap_score)
 return Response({'profile':ProfileSerializer(p).data,'saved':SavedCareerSerializer(SavedCareer.objects.filter(user=request.user).select_related('career'),many=True).data,'recent':[CareerSerializer(v.career).data for v in views],'assessments':AssessmentSerializer(assess,many=True).data,'progress':done,'readiness':readiness,'readiness_breakdown':{'profile_skill_coverage':skill_coverage,'roadmap_completion':roadmap_score,'formula':'70% skill coverage across the career library + 30% roadmap completion; directional, not a hiring probability.'}})
@api_view(['POST'])
@permission_classes([AllowAny])
def password_reset(request):
 user=User.objects.filter(email__iexact=request.data.get('email','')).first()
 if user:
  uid=urlsafe_base64_encode(force_bytes(user.pk));token=default_token_generator.make_token(user);link=f"{settings.FRONTEND_URL}/reset-password?uid={uid}&token={token}";send_mail('Reset your Career Compass password',f'Use this link to reset your password: {link}',settings.DEFAULT_FROM_EMAIL,[user.email])
 return Response({'detail':'If an account exists for this address, a reset link has been sent.'})
@api_view(['POST'])
@permission_classes([AllowAny])
def password_confirm(request):
 try:u=User.objects.get(pk=force_str(urlsafe_base64_decode(request.data['uid'])))
 except Exception:return Response({'detail':'Invalid or expired reset link.'},status=400)
 if not default_token_generator.check_token(u,request.data.get('token','')):return Response({'detail':'Invalid or expired reset link.'},status=400)
 try:validate_password(request.data.get('password',''),u)
 except ValidationError as e:return Response({'password':e.messages},status=400)
 u.set_password(request.data['password']);u.save();return Response({'detail':'Password updated.'})
@api_view(['POST'])
@parser_classes([MultiPartParser,FormParser])
def resume(request):
 f=request.FILES.get('file')
 if not f or f.size>5*1024*1024:return Response({'file':'Upload a file smaller than 5 MB.'},status=400)
 if not f.name.lower().endswith(('.pdf','.docx','.txt')):return Response({'file':'Choose a PDF, DOCX or TXT file.'},status=400)
 text=''
 try:
  if f.name.lower().endswith('.pdf'):
   from pypdf import PdfReader;text=' '.join(p.extract_text() or '' for p in PdfReader(f).pages)
  elif f.name.lower().endswith('.docx'):
   from docx import Document;text=' '.join(p.text for p in Document(f).paragraphs)
  else:text=f.read().decode('utf-8','ignore')
 except Exception:return Response({'file':'Could not read this resume.'},status=400)
 from .recommendation import terms,phrase_hit
 vocab=sorted({s for c in Career.objects.filter(active=True) for s in c.skills});resume_terms=terms(text);found=[s for s in vocab if phrase_hit(s,resume_terms)];p,_=Profile.objects.get_or_create(user=request.user);p.technical_skills=sorted(set(p.technical_skills+found));p.save();return Response({'skills':found,'stored':False})
@api_view(['POST'])
def assistant(request):
 q=request.data.get('question','').strip()
 if not q:return Response({'detail':'Ask a question about an occupation, field, skill or route.'},status=400)
 from .recommendation import terms
 query=terms(q);ranked=[]
 for c in Career.objects.filter(active=True):
  content=' '.join([c.title,c.description,c.category,c.keywords,' '.join(c.skills),' '.join(c.responsibilities),c.education_route])
  overlap=query&terms(content)
  if overlap:ranked.append((len(overlap)/max(1,len(query)),c))
 ranked.sort(key=lambda x:(x[0],x[1].title),reverse=True)
 if not ranked:return Response({'answer':'I could not find enough evidence in the occupation catalogue to answer that. Try naming a field, occupation, skill or study route.','careers':[]})
 matches=[c for _,c in ranked[:3]]
 return Response({'answer':'I can ground this in the occupation catalogue. Compare the roles and follow their linked official sources for current education, exam and licence details.','careers':[{'slug':c.slug,'title':c.title,'field':c.field,'description':c.description,'education_route':c.education_route,'entrance_exams':c.entrance_exams,'licensure':c.licensure,'resources':c.resources} for c in matches]})
