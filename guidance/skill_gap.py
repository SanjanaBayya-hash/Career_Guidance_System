import re
from .recommendation import terms,values
from .skill_synonyms import canonicalize

def analyze(career,owned,free_text=''):
    text=' '.join(values(owned)+[free_text or '']).lower();tokens=terms(text);result=[]
    trusted=career.resources or []
    for skill in career.skills:
        canonical=canonicalize(skill);present=canonical in tokens or bool(re.search(r'(?<!\w)'+re.escape(skill.lower())+r'(?!\w)',text))
        skill_terms=terms(skill);partial=bool(skill_terms&tokens)
        state='acquired' if present else ('weak' if partial else 'missing')
        resource=trusted[0] if trusted else {'title':'National Career Service','url':'https://www.ncs.gov.in/'}
        project=(career.projects or [f'Practise {skill} in a supervised, role-relevant activity.'])[0]
        result.append({'skill':skill,'status':state,'priority':{'acquired':'low','weak':'medium','missing':'high'}[state],'resource':resource,'next_step':f'Practise or document {skill} through a role-relevant supervised activity.' if state!='acquired' else f'Keep evidence of your {skill} work in a portfolio or learning log.','project_recommendation':f'{project} Focus this activity on {skill}.' if state!='acquired' else None})
    return result
