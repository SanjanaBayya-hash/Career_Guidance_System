"""Compact, sourced occupation catalogue and India-specific guidance metadata."""
import json
from pathlib import Path

SOURCE = {
    'name': 'O*NET 31.1 Database by USDOL/ETA',
    'license': 'CC BY 4.0',
    'license_url': 'https://creativecommons.org/licenses/by/4.0/',
    'attribution_url': 'https://www.onetcenter.org/license_db.html',
    'modification_notice': 'Occupation labels and O*NET-SOC codes are mapped from O*NET 31.1. Descriptions, tags and India pathway notes are adapted or added for Career Compass. USDOL/ETA has not approved, endorsed or tested these modifications.'
}
EXAMS = {
    'JEE Main': 'https://jeemain.nta.nic.in/',
    'NEET-UG': 'https://neet.nta.nic.in/',
    'CLAT': 'https://consortiumofnlus.ac.in/clat-2027/',
    'CA Foundation': 'https://www.icai.org/post/foundation-nset',
    'NATA': 'https://coa.gov.in/index1.php?key=registration&lang=1&level=0&lid=4&linkid=3',
    'NID DAT': 'https://admissions.nid.edu/',
    'UCEED': 'https://www.uceed.iitb.ac.in/',
    'UPSC Civil Services': 'https://upsc.gov.in/'
}
ROUTES = {
 'Engineering': 'Common planning route: higher-secondary science with mathematics or an appropriate diploma, then relevant engineering study. Institution/state eligibility and lateral-entry rules vary.',
 'Architecture & Built Environment': 'Architecture education and title/practice are regulated in India. Confirm recognised qualifications and current admission rules with the Council of Architecture and admitting institution.',
 'Medicine & Health': 'Health roles use different recognised programmes and regulators. Verify the exact course, entrance, internship and registration rules with the current regulator and institution.',
 'Science & Research': 'A relevant science degree is a common starting point; research roles may call for postgraduate or doctoral study. The route varies by specialism and employer.',
 'Commerce & Finance': 'Commerce, finance or quantitative study may be relevant. ICAI publishes the CA route; other roles vary by employer and institution.',
 'Management & Business': 'Relevant study and work experience can help, but neither is a universal legal prerequisite. Confirm current employer or programme criteria.',
 'Law & Public Service': 'Law has integrated and graduate-entry study routes. Court practice has separate Bar Council enrolment and AIBE rules. Public recruitment has its own official notices.',
 'Design, Arts & Media': "Degrees, diplomas, apprenticeships and portfolios are possible routes. Entrance exams are programme-specific; verify each institution's current notice.",
 'Education & Training': 'Teacher qualifications depend on learner age, institution and role. Check NCTE and the recruiting authority for recognised qualifications and any TET requirement.',
 'Agriculture & Environment': 'Routes range from vocational and field training to science or engineering degrees. Confirm institution, employer and state-specific requirements.',
 'Hospitality & Tourism': 'Vocational training, apprenticeships, diplomas and degrees are possible routes; requirements vary by role and employer.',
 'Skilled Trades & Technical Work': 'ITI/CTS, apprenticeships and trade-specific vocational training are common routes. Any permit or certificate depends on the work and jurisdiction.',
 'Sports & Recreation': 'Routes vary by sport and role. Coaching or fitness qualifications may be requested by an employer or sport body; check current rules.',
 'Entrepreneurship & Leadership': 'There is no single education or entrance route for starting a business. Registrations and licences depend on activity, location and scale; verify with relevant authorities.',
 'Computing & Digital Technology': 'Routes include relevant degrees, diplomas, vocational training and demonstrated work. Role and employer requirements vary.'
}
FIELD_TAGS = {
 'Engineering':'engineering design maths machines build technical',
 'Architecture & Built Environment':'architecture buildings spatial drawing cities',
 'Medicine & Health':'health care biology patients medicine wellbeing',
 'Science & Research':'science research laboratory data evidence environment',
 'Commerce & Finance':'finance accounting commerce business numbers markets',
 'Management & Business':'management leadership business operations people strategy',
 'Law & Public Service':'law justice government policy public service community',
 'Design, Arts & Media':'design art media writing visual storytelling creative',
 'Education & Training':'education teaching learning children mentoring',
 'Agriculture & Environment':'agriculture farming plants soil environment animals',
 'Hospitality & Tourism':'hospitality food travel tourism events service',
 'Skilled Trades & Technical Work':'trade hands-on repair tools craft construction',
 'Sports & Recreation':'sports sport fitness coaching movement competition',
 'Entrepreneurship & Leadership':'entrepreneurship startup business owner leadership innovation',
 'Computing & Digital Technology':'computing technology software data digital programming'
}
FIELD_PREFERENCES = {
 'Engineering':['hands-on','team','structured'], 'Architecture & Built Environment':['creative','team','structured'],
 'Medicine & Health':['people-facing','team','structured'], 'Science & Research':['research','independent','hands-on'],
 'Commerce & Finance':['structured','independent','team'], 'Management & Business':['people-facing','team','structured'],
 'Law & Public Service':['people-facing','research','structured'], 'Design, Arts & Media':['creative','independent','team'],
 'Education & Training':['people-facing','team','structured'], 'Agriculture & Environment':['field','hands-on','independent'],
 'Hospitality & Tourism':['people-facing','team','hands-on'], 'Skilled Trades & Technical Work':['hands-on','field','structured'],
 'Sports & Recreation':['active','team','people-facing'], 'Entrepreneurship & Leadership':['independent','team','leadership'],
 'Computing & Digital Technology':['independent','research','team']
}
# title, O*NET-SOC, category, task summary, skill tags, education planning band, entrance exam.
ROWS = [
('Civil Engineer','17-2051.00','Engineering','plans and designs infrastructure; inspects works; resolves engineering problems','civil engineering|infrastructure|construction|mathematics',3,'JEE Main'),
('Mechanical Engineer','17-2141.00','Engineering','designs mechanical systems; tests components; investigates failures','mechanical design|machines|physics|manufacturing',3,'JEE Main'),
('Electrical Engineer','17-2071.00','Engineering','designs electrical systems; tests equipment; reviews technical results','electrical systems|circuits|electronics|energy',3,'JEE Main'),
('Chemical Engineer','17-2041.00','Engineering','designs chemical processes; monitors production; improves process safety','chemical processes|chemistry|materials|manufacturing',3,'JEE Main'),
('Agricultural Engineer','17-2021.00','Engineering','applies engineering to farm systems; evaluates equipment; conserves resources','agricultural machinery|water|engineering|sustainability',3,'JEE Main'),
('Architect','17-1011.00','Architecture & Built Environment','plans building spaces; prepares drawings; coordinates project stakeholders','architecture|spatial design|drawing|buildings',3,'NATA'),
('Physician','29-1215.00','Medicine & Health','assesses health; diagnoses conditions; plans patient care','medicine|biology|patient care|diagnosis',4,'NEET-UG'),
('Registered Nurse','29-1141.00','Medicine & Health','assesses care needs; provides nursing care; explains care plans','nursing|health|patient support|biology',3,''),
('Dentist','29-1021.00','Medicine & Health','examines oral health; plans treatment; supports prevention','dentistry|oral health|biology|patient care',4,'NEET-UG'),
('Pharmacist','29-1051.00','Medicine & Health','reviews medicines; supports safe use; communicates medicine information','pharmacy|medicines|chemistry|patient safety',3,''),
('Physical Therapist','29-1123.00','Medicine & Health','assesses movement; plans rehabilitation; monitors progress','rehabilitation|movement|anatomy|patient care',3,''),
('Clinical Laboratory Technologist','29-2011.00','Medicine & Health','performs laboratory tests; handles specimens; records results','laboratory|diagnostics|biology|pathology',3,''),
('Veterinarian','29-1131.00','Medicine & Health','assesses animal health; provides veterinary care; advises on animal welfare','animals|veterinary medicine|biology|public health',4,''),
('Biochemist','19-1021.00','Science & Research','studies chemical processes in living systems; analyzes experimental data','biochemistry|biology|chemistry|research',4,''),
('Microbiologist','19-1022.00','Science & Research','studies microorganisms; conducts laboratory work; reports findings','microbiology|biology|laboratory|public health',4,''),
('Environmental Scientist','19-2041.00','Science & Research','studies environmental conditions; collects evidence; reports findings','environment|climate|conservation|field research',3,''),
('Chemist','19-2031.00','Science & Research','analyzes substances; conducts experiments; documents results','chemistry|materials|laboratory|research',3,''),
('Physicist','19-2012.00','Science & Research','studies physical phenomena; uses mathematical models; reports research','physics|mathematics|energy|research',4,''),
('Statistician','15-2041.00','Science & Research','designs statistical analyses; interprets data; explains uncertainty','statistics|mathematics|data|research',3,''),
('Accountant and Auditor','13-2011.00','Commerce & Finance','examines financial records; prepares reports; checks standards','accounting|audit|tax|financial records',2,'CA Foundation'),
('Financial and Investment Analyst','13-2051.00','Commerce & Finance','analyzes financial information; compares investments; explains findings','finance|investment|markets|economics',3,''),
('Personal Financial Advisor','13-2052.00','Commerce & Finance','discusses financial goals; explains options; prepares plans','personal finance|investing|economics|client service',3,''),
('Actuary','15-2011.00','Commerce & Finance','analyzes financial risk; applies statistical methods; explains assumptions','actuarial mathematics|statistics|insurance|risk',4,''),
('Financial Manager','11-3031.00','Commerce & Finance','directs financial activities; reviews budgets; advises decision makers','finance|budgeting|accounting|leadership',4,''),
('Bookkeeping Clerk','43-3031.00','Commerce & Finance','maintains financial records; classifies transactions; reconciles accounts','bookkeeping|accounting|records|small business',1,''),
('Project Management Specialist','13-1082.00','Management & Business','coordinates project schedules; tracks work; communicates status','planning|coordination|budgets|teamwork',3,''),
('Human Resources Specialist','13-1071.00','Management & Business','supports recruitment; maintains employee information; explains procedures','recruitment|employee relations|training|communication',2,''),
('Marketing Manager','11-2021.00','Management & Business','plans marketing activity; studies audiences; evaluates outcomes','marketing|consumer research|communication|strategy',4,''),
('Management Analyst','13-1111.00','Management & Business','studies organizational practices; analyzes evidence; recommends improvements','business analysis|operations|research|problem solving',3,''),
('Lawyer','23-1011.00','Law & Public Service','advises clients; researches law; prepares legal documents','law|legal research|advocacy|writing',4,'CLAT'),
('Paralegal','23-2011.00','Law & Public Service','organizes case information; conducts legal research; prepares documents','law|research|case files|writing',2,''),
('Police Officer','33-3051.00','Law & Public Service','responds to incidents; protects people and property; documents actions','public safety|community|justice|service',2,''),
('Administrative Services Manager','11-3012.00','Law & Public Service','coordinates administrative services; organizes resources; improves procedures','administration|operations|public service|leadership',3,'UPSC Civil Services'),
('Graphic Designer','27-1024.00','Design, Arts & Media','develops visual concepts; prepares layouts; presents design work','visual design|illustration|branding|communication',2,'NID DAT'),
('Interior Designer','27-1025.00','Design, Arts & Media','plans interior spaces; selects furnishings and materials; communicates concepts','interior design|spatial planning|materials|architecture',2,'NID DAT'),
('Fashion Designer','27-1022.00','Design, Arts & Media','develops apparel concepts; creates design representations; reviews samples','fashion|textiles|drawing|product design',2,'NID DAT'),
('Web and Digital Interface Designer','15-1255.00','Design, Arts & Media','designs interface layouts; prototypes interactions; considers user needs','digital design|interaction|accessibility|visual design',2,'UCEED'),
('Photographer','27-4021.00','Design, Arts & Media','creates photographs; prepares equipment; selects and edits images','photography|visual storytelling|media|art',1,''),
('Writer and Author','27-3043.00','Design, Arts & Media','researches subjects; drafts and revises written material; communicates ideas','writing|storytelling|language|research',1,''),
('Reporter and Correspondent','27-3023.00','Design, Arts & Media','gathers information; verifies facts; prepares news reports','journalism|current affairs|interviewing|writing',2,''),
('Actor','27-2011.00','Design, Arts & Media','interprets roles; rehearses; performs for audiences or recordings','performance|storytelling|theatre|film',1,''),
('Film and Video Editor','27-4032.00','Design, Arts & Media','selects and arranges footage; shapes sequences; prepares video','film|editing|storytelling|media',2,''),
('Preschool Teacher','25-2011.00','Education & Training','plans activities; supports child learning; communicates with families','early childhood|teaching|child development|care',2,''),
('Elementary School Teacher','25-2021.00','Education & Training','plans lessons; teaches foundational subjects; assesses learning','teaching|children|learning|community',3,''),
('Secondary School Teacher','25-2031.00','Education & Training','teaches a subject; prepares activities; assesses students','teaching|subject learning|mentoring|education',3,''),
('Postsecondary Teacher','25-1081.00','Education & Training','teaches postsecondary learners; prepares course material; may conduct research','higher education|research|teaching|subject expertise',4,''),
('Special Education Teacher','25-2056.00','Education & Training','adapts instruction; supports individual learning needs; monitors progress','inclusive education|teaching|learning support|child development',3,''),
('Farmer and Agricultural Manager','11-9013.00','Agriculture & Environment','plans farm operations; manages resources; produces agricultural goods','farming|crops|livestock|agricultural operations',1,''),
('Soil and Plant Scientist','19-1013.00','Agriculture & Environment','studies soil and plant systems; conducts field or lab research; reports results','soil|plants|agriculture|research',3,''),
('Food Scientist and Technologist','19-1012.00','Agriculture & Environment','studies food products and processes; analyzes quality; documents findings','food science|processing|quality|chemistry',3,''),
('Lodging Manager','11-9081.00','Hospitality & Tourism','coordinates lodging operations; supports guest service; organizes staff work','hospitality|travel|customer service|operations',2,''),
('Chef and Head Cook','35-1011.00','Hospitality & Tourism','prepares food; coordinates kitchen work; maintains product quality','cooking|food|kitchen operations|hospitality',1,''),
('Meeting and Event Planner','13-1121.00','Hospitality & Tourism','coordinates event details; manages schedules; works with clients and suppliers','events|planning|hospitality|communication',2,''),
('Electrician','47-2111.00','Skilled Trades & Technical Work','installs and maintains electrical systems; diagnoses faults; follows safety procedures','electrical wiring|installation|maintenance|tools',1,''),
('Plumber','47-2152.00','Skilled Trades & Technical Work','installs and repairs plumbing systems; inspects work; follows safety procedures','plumbing|pipes|repair|tools',1,''),
('Heating and Air Conditioning Mechanic','49-9021.00','Skilled Trades & Technical Work','installs or services HVAC equipment; diagnoses faults; maintains systems','HVAC|mechanical repair|heating|cooling',1,''),
('Welder','51-4121.00','Skilled Trades & Technical Work','joins metal parts; uses welding equipment; inspects finished work','welding|metalwork|fabrication|manufacturing',1,''),
('Automotive Service Technician','49-3023.00','Skilled Trades & Technical Work','inspects vehicles; diagnoses issues; maintains and repairs components','automotive|mechanics|diagnosis|repair',1,''),
('Machinist','51-4041.00','Skilled Trades & Technical Work','operates machine tools; produces parts; checks dimensions','machining|manufacturing|precision|machine tools',1,''),
('Solar Photovoltaic Installer','47-2231.00','Skilled Trades & Technical Work','installs photovoltaic systems; works with electrical components; follows safety procedures','solar|renewable energy|electrical work|installation',1,''),
('Athlete','27-2021.00','Sports & Recreation','trains and competes in a sport; maintains performance; follows coaching plans','sports|competition|fitness|performance',1,''),
('Coach and Scout','27-2022.00','Sports & Recreation','instructs participants; plans practice; evaluates performance','sports|coaching|youth development|fitness',2,''),
('Exercise Trainer and Group Fitness Instructor','39-9031.00','Sports & Recreation','instructs exercise; demonstrates movement; supports participant progress','fitness|health|coaching|movement',1,''),
('Chief Executive','11-1011.00','Entrepreneurship & Leadership','sets organizational direction; makes executive decisions; leads an organization','entrepreneurship|startup|business|leadership',4,''),
('Software Developer','15-1252.00','Computing & Digital Technology','designs and develops software; tests applications; resolves technical issues','software|programming|systems|technology',3,''),
('Data Scientist','15-2051.00','Computing & Digital Technology','analyzes data; builds statistical or computational models; explains findings','data|statistics|analytics|research',4,''),
('Information Security Analyst','15-1212.00','Computing & Digital Technology','reviews security risks; investigates events; supports information protection','cybersecurity|networks|investigation|risk',3,'')]

LICENSES = {
 'Architect': ('Council of Architecture registration is required to use the title and practise as an architect in India.', 'https://coa.gov.in/index1.php?key=registration&lang=1&level=0&lid=4&linkid=3'),
 'Physician': ('Registration in a State Medical Register/National Medical Register is required to practise medicine in India.', 'https://nmc.org.in/document-viewer/stream?download=1&file=https%3A%2F%2Fnmc.org.in%2FFAQ_NMCACT_pdf-1-1.pdf'),
 'Registered Nurse': ('Nursing programme recognition and registration are governed by INC/state nursing councils; check current programme and state rules.', 'https://www.indiannursingcouncil.org/nursingprograms'),
 'Dentist': ('Check recognised qualifications and registration requirements with the National Dental Commission and relevant state authority. Its website indicates that it is in transition; verify current notices.', 'https://dciindia.gov.in/'),
 'Pharmacist': ('Check recognised qualifications and registration with the Pharmacy Council of India and relevant State Pharmacy Council.', 'https://pci.nic.in/'),
 'Lawyer': ('Practice requires applicable State Bar Council enrolment and the Bar Council of India AIBE/certificate-of-practice process.', 'https://www.barcouncilofindia.org/info/aibe-info')
}

def records():
    out=[]
    for title,code,field,tasks,skill_text,band,exam in ROWS:
        slug=title.lower().replace('&','and').replace(' ','-').replace('/','-').replace("'",'')
        onet_url='https://www.onetonline.org/link/summary/'+code
        resources=[{'title':'O*NET occupation profile','url':onet_url},{'title':'India National Career Service','url':'https://www.ncs.gov.in/'}]
        exams=[]
        if exam:
            exams=[{'name':exam,'url':EXAMS[exam],'note':'Some relevant programmes use this examination. Check current official notices and each institution; it is not a universal occupation requirement.'}]
            resources.append({'title':exam+' official information','url':EXAMS[exam]})
        licence=[]
        if title in LICENSES:
            label,url=LICENSES[title];licence=[{'label':label,'url':url}];resources.append({'title':'Regulator information','url':url})
        activities=tasks.split('; ')
        category_tags=FIELD_TAGS[field].split()
        project='Learning activity: create a small, supervised portfolio example that demonstrates how you would '+activities[0]+'. Use a fictional or public brief; do not represent it as certified professional work.'
        out.append({'slug':slug,'title':title,'onet_code':code,'category':field,'field':field,'description':title+': '+tasks+'.','skills':skill_text.split('|'),'technologies':[],'responsibilities':activities,'growth':[],'keywords':' '.join(set(skill_text.split('|')+category_tags)),'interests':list(dict.fromkeys(skill_text.split('|')+category_tags)),'activities':activities,'work_preferences':FIELD_PREFERENCES[field],'education_band':band,'education_route':ROUTES[field],'entrance_exams':exams,'licensure':licence,'projects':[project],'resources':resources,'source_url':onet_url,'india_sources':[resource['url'] for resource in resources if resource['url']!='https://www.ncs.gov.in/']})
    return out

def write_sample_dataset(path=None):
    path=Path(path or Path(__file__).resolve().parent.parent/'sample_data'/'careers.json')
    doc={'attribution':{**SOURCE,'source_url':'https://www.onetcenter.org/license_db.html'},'roles':records()}
    path.write_text(json.dumps(doc,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    return len(doc['roles'])

