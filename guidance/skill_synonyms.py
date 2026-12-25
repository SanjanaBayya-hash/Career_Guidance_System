"""Small, auditable aliases for common skill wording; no external model needed."""
ALIASES={
 'python programming':['python','python programming','python developer'],
 'accounting':['accounting','bookkeeping','accounts','financial accounting'],
 'patient care':['patient care','care for patients','clinical care','bedside care'],
 'nursing':['nursing','registered nurse','rn','nurse'],
 'visual design':['visual design','graphic design','visual communication','layout design'],
 'mechanical design':['mechanical design','machine design','mechanical engineering'],
 'agriculture':['agriculture','farming','agri','agricultural work'],
 'legal research':['legal research','law research','case law research'],
 'writing':['writing','written communication','content writing','copywriting'],
 'teaching':['teaching','instruction','lesson planning','tutoring'],
 'statistics':['statistics','statistical analysis','quantitative analysis'],
 'data analysis':['data analysis','analyzing data','analytics','data analytics'],
 'electrical systems':['electrical systems','electrical work','electricity','electrical wiring'],
 'project coordination':['project coordination','project planning','project management'],
 'customer service':['customer service','guest service','client service','customer support'],
 'repair':['repair','maintenance','troubleshooting','fault diagnosis'],
 'research':['research','investigation','study','experimentation'],
 'programming':['programming','coding','software development','software engineering'],
 'leadership':['leadership','team leadership','leading teams','people management'],
 'public speaking':['public speaking','presentation','presenting','oral communication']
}
def canonicalize(text):
 value=(text or '').lower().strip()
 for canonical,aliases in ALIASES.items():
  if value==canonical or value in aliases:return canonical
 return value
def canonical_set(values):
 out=set()
 for value in values or []:
  if not isinstance(value,str):continue
  canonical=canonicalize(value)
  if canonical:out.add(canonical)
 return out
