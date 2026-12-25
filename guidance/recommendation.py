"""Explainable two-stage career ranking; scores are guidance signals, not probabilities."""
import re
from .skill_synonyms import ALIASES,canonicalize

WEIGHTS={'skills':0.35,'interests':0.30,'education':0.20,'work_preferences':0.15}
LEVELS={'school_10':1,'class_10':1,'iti':1,'school_12':2,'class_12':2,'higher_secondary':2,'diploma':2,'undergraduate':3,'bachelor':3,'graduate':3,'professional':4,'postgraduate':4,'masters':4,'doctoral':4,'phd':4}
STOP={'a','an','and','are','as','at','be','by','for','from','have','how','i','in','is','it','me','my','of','on','or','the','to','want','what','with','work','would','you'}

def values(value):
    if value is None:return []
    if isinstance(value,str):return [item.strip() for item in re.split(r'[,;\n]',value) if item.strip()]
    return [item for item in value if isinstance(item,str) and item.strip()] if isinstance(value,(list,tuple,set)) else []

def terms(text):
    raw=(text or '').lower();found=set(re.findall(r'[a-z][a-z0-9+#.-]*',raw))-STOP
    for canonical,aliases in ALIASES.items():
        if any(re.search(r'(?<!\w)'+re.escape(alias)+r'(?!\w)',raw) for alias in [canonical,*aliases]):found.add(canonical)
    return found

def phrase_hit(phrase,token_set):
    normalized=canonicalize(phrase)
    if normalized in token_set:return True
    p=terms(normalized)
    return bool(p and len(p&token_set)>=max(1,(len(p)+1)//2))

def level_rank(profile):
    key=(profile.get('education_level') or '').strip().lower().replace(' ','_')
    if key in LEVELS:return LEVELS[key]
    text=' '.join([str(profile.get('education','')),str(profile.get('education_stream',''))]).lower()
    if any(x in text for x in ['phd','doctorate','postgraduate','master']):return 4
    if any(x in text for x in ['bachelor','undergraduate','degree','graduate']):return 3
    if 'diploma' in text:return 2
    if any(x in text for x in ['12th','class 12','higher secondary','hsc']):return 2
    if any(x in text for x in ['10th','class 10','secondary']):return 1
    return None

def score_coverage(targets,token_set):
    targets=list(dict.fromkeys(values(targets)))
    if not targets:return 0.0,[]
    matched=[item for item in targets if phrase_hit(item,token_set)]
    return round(100*len(matched)/len(targets),1),matched

def field_shortlist(profile,careers):
    """Shortlist fields from interests, activities, skills and stream; education never excludes a field."""
    interest_terms=terms(' '.join(values(profile.get('interests'))+[str(profile.get('goals',''))]))
    activity_terms=terms(' '.join(values(profile.get('preferred_activities'))+values(profile.get('work_preferences'))))
    skill_terms=terms(' '.join(values(profile.get('technical_skills'))+values(profile.get('soft_skills'))+values(profile.get('strengths'))+[str(profile.get('skills_description',''))]))
    stream=terms(str(profile.get('education_stream','')))
    stream_map={'science':{'medicine','health','science','engineering'},'biology':{'medicine','health','science','agriculture'},'commerce':{'commerce','finance','management'},'arts':{'arts','design','media','education','law'},'humanities':{'law','education','media','public'},'vocational':{'trades','technical','hospitality','agriculture'},'diploma':{'engineering','trades','technical'}}
    fields=sorted({c.field or c.category for c in careers});ranked=[]
    for field in fields:
        group=[c for c in careers if (c.field or c.category)==field]
        tags=set()
        for career in group:tags.update(terms(' '.join(values(career.interests)+values(career.activities)+values(career.work_preferences)+[career.title,career.category,career.keywords])))
        def coverage(signal,cap):return 100*len(signal&tags)/max(1,min(cap,len(signal))) if signal else 0.0
        interest=coverage(interest_terms,5);activity=coverage(activity_terms,4);skill=coverage(skill_terms,5)
        stream_score=0
        for marker,related in stream_map.items():
            if marker in stream and any(word in field.lower() for word in related):stream_score=100
        score=round(.42*interest+.28*activity+.18*stream_score+.12*skill,1)
        ranked.append((field,score))
    ranked.sort(key=lambda item:(item[1],item[0]),reverse=True)
    positive=[field for field,score in ranked if score>0]
    return positive[:6]

def recommend(profile,careers,limit=5):
    interests=values(profile.get('interests'));activities=values(profile.get('preferred_activities'));prefs=values(profile.get('work_preferences'))
    skills=values(profile.get('technical_skills'))+values(profile.get('soft_skills'))+values(profile.get('strengths'))
    skill_terms=terms(' '.join(skills+[str(profile.get('skills_description',''))]))
    interest_terms=terms(' '.join(interests+[str(profile.get('goals',''))]))
    activity_terms=terms(' '.join(activities+prefs))
    info_count=sum(bool(x) for x in [interests,activities,skills,profile.get('skills_description'),profile.get('goals'),profile.get('bio')])
    questions=[]
    if not level_rank(profile):questions.append({'key':'education_level','question':'What is your highest completed education level and stream? Include any diploma, degree or training.'})
    if not interests:questions.append({'key':'interests','question':'Which topics, problems or communities interest you, even if they are outside your current field?'})
    if not activities:questions.append({'key':'preferred_activities','question':'Which activities would you enjoy most: helping people, designing, investigating, making or repairing, teaching, organizing, working outdoors, or something else?'})
    if info_count<2:
        return {'insufficient_information':True,'message':'There is not enough information to rank careers honestly yet. Add the details below; you can describe them in your own words.','follow_up_questions':questions,'results':[],'score_note':'Career scores are guidance-fit scores, not hiring probabilities.'}
    shortlisted=field_shortlist(profile,careers)
    if not shortlisted:
        return {'insufficient_information':True,'message':'I could not identify a field from these answers. A little more detail will make the comparison more useful.','follow_up_questions':questions or [{'key':'interests','question':'What topics or activities would you like your work to involve?'}],'results':[],'score_note':'Career scores are guidance-fit scores, not hiring probabilities.'}
    current=level_rank(profile);ranked=[]
    for career in careers:
        field=career.field or career.category
        if field not in shortlisted:continue
        skill_score,matched=score_coverage(career.skills,skill_terms)
        interest_targets=values(career.interests)+re.findall(r'[a-z][a-z0-9+#.-]*',career.title+' '+career.category+' '+career.keywords)
        interest_score,interest_matches=score_coverage(interest_targets,interest_terms)
        career_prefs=set(values(career.work_preferences));profile_prefs={x.lower().replace(' ','-') for x in activities+prefs}
        pref_matches=sorted(career_prefs&profile_prefs)
        role_activity_terms=terms(' '.join(values(career.activities)))
        activity_overlap=bool(role_activity_terms&activity_terms)
        pref_score=round(100*len(pref_matches)/max(1,len(career_prefs)),1) if career_prefs else (50.0 if activity_overlap else 0.0)
        if activity_overlap:pref_score=max(pref_score,50.0)
        education_score=0.0 if current is None else float(max(0,100-25*max(0,career.education_band-current)))
        components={'skills':skill_score,'interests':interest_score,'education':education_score,'work_preferences':pref_score}
        score=round(sum(components[key]*weight for key,weight in WEIGHTS.items()),1)
        label='Strong' if score>=70 else ('Moderate' if score>=45 else 'Exploratory')
        gap=max(0,career.education_band-current) if current is not None else None
        reasons=[]
        if interest_matches:reasons.append('Interest signals matched: '+', '.join(interest_matches[:4])+'.')
        if matched:reasons.append('Skill evidence matched: '+', '.join(matched[:4])+'.')
        if pref_matches or activity_overlap:reasons.append('Your preferred work activities overlap with this occupation.')
        if gap:reasons.append('This path likely needs additional formal study; the band is a planning estimate, not an eligibility decision.')
        elif current is not None:reasons.append('Your current study level is at or above the catalogue planning band; check the official route for this role.')
        if not reasons:reasons.append('This is an exploratory match based on limited profile signals.')
        ranked.append({'career':career,'score':score,'label':label,'score_breakdown':{'skill_match':skill_score,'interest_match':interest_score,'education_route_alignment':education_score,'work_preference_match':pref_score,'weights':WEIGHTS},'reasons':reasons,'matched_skills':matched,'missing_skills':[s for s in career.skills if s not in matched],'shortlisted_field':field,'education_gap_bands':gap})
    ranked.sort(key=lambda item:(item['score'],item['score_breakdown']['interest_match'],item['career'].title),reverse=True)
    return {'insufficient_information':False,'shortlisted_fields':shortlisted,'follow_up_questions':questions,'results':ranked[:max(1,min(limit,5))],'score_note':'Weighted guidance-fit score: skills 35%, interests 30%, education-route alignment 20%, work preferences 15%. Education bands are approximate planning signals, not formal eligibility checks. Scores are not hiring probabilities.'}
