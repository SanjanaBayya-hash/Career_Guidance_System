def build(career):
    resources=career.resources or [{'title':'India National Career Service','url':'https://www.ncs.gov.in/'}]
    skills=career.skills or []
    project=(career.projects or [f'Create a supervised learning example related to {career.title}.'])[0]
    phases=[
      {'id':'phase-1','title':'Explore the work','duration':'Self-paced','topics':career.responsibilities[:3],'resources':resources[:2],'exercises':['Compare the listed work activities with your interests and preferred work setting.'],'project':'Write a short reflection on which tasks fit you and which you want to explore.'},
      {'id':'phase-2','title':'Build role skills','duration':'Self-paced','topics':skills[:4],'resources':resources[:2],'exercises':[f'Find a supervised practice activity for {skill} through a recognised course, employer or training provider.' for skill in skills[:4]],'project':project},
      {'id':'phase-3','title':'Check the India pathway','duration':'Self-paced','topics':[career.education_route]+[x.get('label',x.get('name','')) for x in (career.entrance_exams or [])+ (career.licensure or [])],'resources':resources,'exercises':['Verify current admission, recognition, examination and registration rules with the linked official authority.'],'project':'Create a personal next-step checklist using the official notices linked for this occupation.'}
    ]
    return phases
