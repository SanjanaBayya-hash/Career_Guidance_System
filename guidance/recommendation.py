from .preprocessing import preprocess
from .feature_extraction import vectorize
from .similarity import rank
def recommend(profile,careers,limit=5):
 user=' '.join([profile.get('bio',''),profile.get('goals',''),profile.get('education',''),profile.get('experience',''),' '.join(profile.get('technical_skills',[])),' '.join(profile.get('soft_skills',[])),' '.join(profile.get('interests',[]))]); user=preprocess(user)
 docs=[preprocess(' '.join([c.title,c.description,c.category,' '.join(c.skills),' '.join(c.technologies),c.keywords])) for c in careers]
 if not user:return []
 model,matrix=vectorize(docs+[user]);scores=rank(matrix[-1],matrix[:-1]);out=[];acquired=set(preprocess(user).split())
 for i in scores.argsort()[::-1][:limit]:
  career=careers[i];matched=[s for s in career.skills if set(preprocess(s).split()) & acquired];missing=[s for s in career.skills if s not in matched];score=round(float(scores[i])*100,1)
  out.append({'career':career,'score':score,'matched_skills':matched,'missing_skills':missing,'reasons':[f"Your profile aligns with {career.category.lower()} work",f"{len(matched)} listed skills overlap with your profile",'Interest and experience text contributed to the match']})
 return out
