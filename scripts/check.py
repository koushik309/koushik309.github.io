from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote,parse_qs
import re
S=Path(__file__).resolve().parents[1]/'site'
class Page(HTMLParser):
 def __init__(self): super().__init__(); self.refs=[]; self.ids=set(); self.lang=None; self.title=False; self.project_statuses=[]; self.planned_section=None; self.in_planned=False; self.linkedin=None; self.images=[]; self.print_href=None
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='html': self.lang=a.get('lang')
  if tag=='title': self.title=True
  if 'id' in a: assert a['id'] not in self.ids; self.ids.add(a['id'])
  if tag=='details' and a.get('id')=='planned-projects':
   assert self.planned_section is None
   self.planned_section='open' not in a
   self.in_planned=True
  if tag=='article' and 'data-project' in a:
   self.project_statuses.append((a.get('data-status'),self.in_planned))
  if tag=='img': self.images.append(a.get('src'))
  if tag=='a' and a.get('id')=='print-profile': self.print_href=a.get('href')
  if tag=='a' and a.get('id')=='linkedin-contact':
   self.linkedin=a.get('href')
  for k in ('href','src'):
   if k in a:self.refs.append(a[k])
 def handle_endtag(self,tag):
  if tag=='details': self.in_planned=False
pages={}
for f in S.rglob('*.html'):
 p=Page();p.feed(f.read_text(encoding='utf8'));assert p.lang in ['en','de'] and p.title and 'main' in p.ids,f;pages[f.resolve()]=p
import json
projects=json.loads((S.parent/'projects.json').read_text(encoding='utf8'))
expected={S/'index.html',S/'de/index.html',S/'resume.html',S/'de/resume.html'}
for project in projects:
 for prefix in ('','de/'):
  expected.add(S/prefix/'projects'/f'{project["id"]}.html')
assert set(pages)=={f.resolve() for f in expected},(len(pages),len(expected))
priority={'active':0,'analysing':1,'completed':3}
resume_versions=set()
for path in (S/'index.html', S/'de/index.html'):
 p=pages[path.resolve()]
 assert len(p.project_statuses)==len(projects),path
 main=[status for status,planned in p.project_statuses if not planned]
 collapsed=[status for status,planned in p.project_statuses if planned]
 assert 'planned' not in main and all(status=='planned' for status in collapsed),path
 ranks=[priority.get(status,2) for status in main]
 assert ranks==sorted(ranks),path
 assert p.planned_section==(True if collapsed else None),path
 assert p.linkedin=='https://www.linkedin.com/in/koushik-varma-chittari-vuddanti/',path
 print_url=urlsplit(p.print_href)
 params=parse_qs(print_url.query)
 assert print_url.path=='resume.html' and params.get('print')==['1'],path
 assert len(params.get('v',[]))==1 and re.fullmatch('[0-9a-f]{16}',params['v'][0]),path
 resume_versions.add(params['v'][0])
 homepage=path.read_text(encoding='utf8')
 assert 'automation &amp; software delivery' in homepage,path
 assert '<b>inspiration:</b> &quot;I can do this, all day long&quot;' in homepage,path
 assert '<b>portfolio:</b> evolving' not in homepage,path
 print(f'Validated project order, collapsed planned projects and LinkedIn: {p.lang}')
assert len(resume_versions)==1
resume_version=next(iter(resume_versions))
experience=json.loads((S.parent/'experience.json').read_text(encoding='utf8'))
education=json.loads((S.parent/'education.json').read_text(encoding='utf8'))
skills=json.loads((S.parent/'skills.json').read_text(encoding='utf8'))
assert all(item.get('role_de') for item in experience)
assert all(len(item['skills'])==len(item.get('skills_de',[])) for item in skills)
for lang,prefix in (('en',''),('de','de/')):
 path=S/prefix/'resume.html'
 p=pages[path.resolve()]
 assert p.lang==lang,path
 assert {'resume-summary','resume-experience','resume-skills','resume-education','resume-projects','resume-languages','print-resume'} <= p.ids,path
 assert all('resume-role-'+x['id'] in p.ids for x in experience),path
 assert all('resume-education-'+x['id'] in p.ids for x in education),path
 assert p.images==([f'../assets/resume-portrait.jpg?v={resume_version}'] if lang=='de' else []),path
 base='../' if lang=='de' else ''
 other='../resume.html' if lang=='de' else 'de/resume.html'
 assert all(f'{ref}?v={resume_version}' in p.refs for ref in (base+'assets/resume.css',base+'assets/resume.js',other)),path
 resume_html=path.read_text(encoding='utf8')
 for key,label,href in (
  ('github','GitHub','https://github.com/koushik309'),
  ('linkedin','LinkedIn','https://www.linkedin.com/in/koushik-varma-chittari-vuddanti/'),
  ('portfolio','Portfolio','https://koushik309.github.io'),
 ):
  assert f'id="resume-link-{key}" href="{href}">{label}</a>' in resume_html,path
 assert ('German: B2–C1 (CEFR)' if lang=='en' else 'Deutsch: B2–C1 (GER)') in resume_html,path
 assert 'B1 (Goethe)' not in resume_html,path
 if lang=='de':
  assert all(f'<h3>{item["role_de"]}</h3>' in resume_html for item in experience),path
  assert all(f'<h3>{item["role"]}</h3>' not in resume_html for item in experience),path
  for term in ('Modulare Architektur','Verteilte Dienste','Modultests','Fortgeschrittenes SQL','Vektordatenbanken','Hardware-Sicherheitsmodule (HSM)','Technische Entwurfsentscheidungen','Bildklassifikation','Spurerkennung'):
   assert term in resume_html,(path,term)
  assert all(term not in resume_html for term in ('Modular architecture','Distributed services','Unit testing','Advanced SQL','Vector databases','Technical design decisions','Image classification','Lane Detection &amp; Braking Simulation')),path
  for item in projects:
   if item.get('name_de') and item['status'] not in ('planned','closed'):
    assert item['name_de'] in resume_html,path
 else:
  assert all(f'<h3>{item["role"]}</h3>' in resume_html for item in experience),path
 print(f'Validated complete language-specific resume and photo policy: {lang}')
for f,p in pages.items():
 for ref in p.refs:
  u=urlsplit(ref)
  if u.scheme or u.netloc:continue
  target=(f.parent/unquote(u.path)).resolve() if u.path else f
  assert target.exists(),(f,ref)
  if u.fragment and target in pages:assert u.fragment in pages[target].ids,(f,ref)
print(f'Passed: {len(pages)} pages, language attributes, unique IDs, local links and fragments')
