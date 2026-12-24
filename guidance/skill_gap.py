def analyze(career,owned):
 owned_text=' '.join(owned).lower();owned_tokens=set(owned_text.replace('/',' ').replace('-',' ').split());result=[]
 for skill in career.skills:
  tokens=set(skill.lower().replace('/',' ').replace('-',' ').split());match=skill.lower() in owned_text;weak=bool(tokens & owned_tokens)
  state='acquired' if match else ('weak' if weak else 'missing');priority={'acquired':'low','weak':'medium','missing':'high'}[state]
  result.append({'skill':skill,'status':state,'priority':priority,'resource':f"https://www.google.com/search?q={skill.replace(' ','+')}+course"})
 return result
