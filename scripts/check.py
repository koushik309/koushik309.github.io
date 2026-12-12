from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote
S=Path(__file__).resolve().parents[1]/'site'
class Page(HTMLParser):
 def __init__(self): super().__init__(); self.refs=[]; self.ids=set(); self.lang=None; self.title=False
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='html': self.lang=a.get('lang')
  if tag=='title': self.title=True
  if 'id' in a: assert a['id'] not in self.ids; self.ids.add(a['id'])
  for k in ('href','src'):
   if k in a:self.refs.append(a[k])
pages={}
for f in S.rglob('*.html'):
 p=Page();p.feed(f.read_text(encoding='utf8'));assert p.lang in ['en','de'] and p.title and 'main' in p.ids,f;pages[f.resolve()]=p
import json
projects=json.loads((S.parent/'projects.json').read_text(encoding='utf8'))
expected={S/'index.html',S/'de/index.html'}
for project in projects:
 for prefix in ('','de/'):
  expected.add(S/prefix/'projects'/f'{project["id"]}.html')
assert set(pages)=={f.resolve() for f in expected},(len(pages),len(expected))
for f,p in pages.items():
 for ref in p.refs:
  u=urlsplit(ref)
  if u.scheme or u.netloc:continue
  target=(f.parent/unquote(u.path)).resolve() if u.path else f
  assert target.exists(),(f,ref)
  if u.fragment and target in pages:assert u.fragment in pages[target].ids,(f,ref)
print(f'Passed: {len(pages)} pages, language attributes, unique IDs, local links and fragments')
