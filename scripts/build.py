import json, html, pathlib, os, urllib.request, hashlib
R=pathlib.Path(__file__).resolve().parents[1]
S=R/'site'
projects=json.loads((R/'projects.json').read_text(encoding='utf8'))
esc=html.escape
url='https://koushik309.github.io'
gh='https://github.com/koushik309'
contact_email="koushikvarmaa0309@gmail.com"
linkedin_url="https://www.linkedin.com/in/koushik-varma-chittari-vuddanti/"
extra=['mask_detection_percentage','gentic_algo1','Reinforcement_Learning-309','matlab','Solidworks','angular_18','database-app','pytest','file-organizer-bash','Backup_manager','backup-manager-shell','service-a','service-b','Actions','Workflows','painting_with_AI']
from datetime import datetime, timezone
from project_status import display_status, latest_commit_at, TRACKED_STATES
from resume import render_resume
metadata={}
activity={}
private_token=os.getenv('PORTFOLIO_METADATA_TOKEN','').strip()
for p in projects:
    repo=p.get('repo')
    if not repo:continue
    # Optional explicitly approved snapshot. Evaluate at its recorded check time,
    # never advance its clock when current repository activity is unavailable.
    snapshot=p.get('activity_snapshot',{})
    if snapshot.get('pushed_at') and snapshot.get('checked_at'):
        activity[repo]=(snapshot['pushed_at'],snapshot['checked_at'])
    if os.getenv('REFRESH_GITHUB')!='1':continue
    if p.get('private') and (not private_token or p['status'] not in TRACKED_STATES):
        if p.get('private') and p['status'] in TRACKED_STATES:
            print('Private repository commit refresh skipped (token unavailable):',repo)
        continue
    try:
        headers={'Accept':'application/vnd.github+json','User-Agent':'engineering-portfolio'}
        if p.get('private'):headers['Authorization']='Bearer '+private_token
        repo_url='https://api.github.com/repos/koushik309/'+repo
        def get_json(api_url):
            req=urllib.request.Request(api_url,headers=headers)
            with urllib.request.urlopen(req,timeout=10) as response:
                return json.load(response)
        d=get_json(repo_url)
        if d.get('full_name','').lower()!=('koushik309/'+repo).lower() or d.get('private')!=bool(p.get('private')):
            continue
        if p['status'] in TRACKED_STATES:
            committed=latest_commit_at(get_json,repo_url)
            if committed:
                activity[repo]=(committed,datetime.now(timezone.utc).isoformat())
            else:
                # Verified empty repository: do not reuse an older snapshot.
                activity.pop(repo,None)
            if committed and not p.get('private'):metadata[repo]=committed[:10]
        elif not p.get('private') and d.get('pushed_at'):
            metadata[repo]=d['pushed_at'][:10]
    except Exception:
        print('Optional repository commit activity unavailable:',repo)
# Apply the derived state to all cards, filters and detail pages.
for p in projects:
    repo=p.get('repo')
    if repo in activity:
        p['status']=display_status(p['status'],*activity[repo])
T={
'en':dict(projects='Projects',experience='Experience',education='Education',skills='Skills',contact='Contact',intro='ENGINEERING PORTFOLIO',hi='Hi, I’m',lead='I build software that connects perception, control and physical hardware. At Innofarming, I built Raspberry Pi based robotic arms for cutting plant leaves. My work also covers embedded systems, computer vision, test automation and software delivery, supported by ROS 2 simulation projects.',explore='Explore projects',profile='Print résumé',section='Engineering Work',desc='Project case studies with technical context, documented limitations and next steps. Linked planned projects become Working when commits are detected. If the latest verified commit is more than five days old, the status is Analysing issues; a new commit returns it to Working. This is an activity indicator, not a confirmed defect. Completed and closed projects are unchanged.',all='All',software='Software',devops='DevOps',ai='AI / ML',embedded='Embedded / ROS',active='Working',analysing='Analysing issues',planned='Planned',planned_section='Planned projects',documented='Documented',completed='Completed',closed='Closed prototype',academic='Academic',case='Case study',source='Repository',other='Additional repositories',otherdesc='Selected public learning and experimental repositories. Listing does not imply original authorship or completion; inspect source and attribution.',expintro='Professional experience across medical technology, embedded systems, agricultural technology and enterprise software — responsibilities, engineering contributions and technology stacks.',sintro='Explore technical capabilities across professional experience and independent projects. Search by tool or domain, and follow the experience and project links for context.',road='Development roadmap',roadintro='Proposed next steps, not completed milestones.',r1='Local AI Assistant',r1d='Define a user workflow, build a local prototype, and measure task quality, latency and failure handling.',r2='ROS 2 research & simulation',r2d='Develop planned robotics experiments with reproducible tests and measured results.',connect='Let’s connect',contacttext='Interested in working together? Get in touch for engineering roles, technical collaborations and project discussions.',back='Back to projects',problem='Problem',approach='Engineering approach',quality='Validation and limitations',next='Next steps',toggle='Toggle color theme',updated='Public repository activity',skip='Skip to content',footer='Built for continuous learning.'),
'de':dict(projects='Projekte',experience='Erfahrung',education='Ausbildung',skills='Kenntnisse',contact='Kontakt',intro='ENGINEERING-PORTFOLIO',hi='Hallo, ich bin',lead='Ich entwickle Software, die Wahrnehmung, Steuerung und reale Hardware verbindet. Bei Innofarming habe ich Roboterarme auf Basis eines Raspberry Pi zum Schneiden von Pflanzenblättern gebaut. Weitere Schwerpunkte sind Embedded Systems, Computer Vision, Testautomatisierung und Softwareauslieferung, ergänzt durch ROS-2-Simulationsprojekte.',explore='Projekte ansehen',profile='Lebenslauf drucken',section='Engineering-Projekte',desc='Projektbeschreibungen mit technischem Kontext, dokumentierten Grenzen und nächsten Schritten. Verknüpfte geplante Projekte wechseln bei erkannten Commits zu In Arbeit. Liegt der letzte verifizierte Commit mehr als fünf Tage zurück, lautet der Status Problemanalyse; ein neuer Commit setzt ihn zurück auf In Arbeit. Dies ist ein Aktivitätsindikator, kein bestätigter Fehler. Abgeschlossene Projekte bleiben unverändert.',all='Alle',software='Software',devops='DevOps',ai='KI / ML',embedded='Embedded / ROS',active='In Arbeit',analysing='Problemanalyse',planned='Geplant',planned_section='Geplante Projekte',documented='Dokumentiert',completed='Abgeschlossen',closed='Prototyp abgeschlossen',academic='Studienprojekt',case='Projekt ansehen',source='Repository',other='Weitere Repositories',otherdesc='Ausgewählte öffentliche Lern- und Experimentierprojekte. Die Auflistung bedeutet weder eigene Urheberschaft noch Abschluss; Quellcode und Herkunft prüfen.',expintro='Berufserfahrung in Medizintechnik, Embedded Systems, Agrartechnologie und Unternehmenssoftware mit Aufgaben, technischen Beiträgen und eingesetzten Technologien.',sintro='Technische Kenntnisse aus Beruf und eigenen Projekten. Nach Werkzeugen oder Fachbereichen suchen und über die verlinkten Erfahrungen und Projekte den Kontext entdecken.',road='Entwicklungsplan',roadintro='Vorgeschlagene nächste Schritte, keine abgeschlossenen Meilensteine.',r1='Lokaler KI-Assistent & ConceptAI',r1d='Lokalen Sprach-/Text-MVP, begrenzte Engineering-Agenten und Dokumentlernen mit Quellen entwickeln.',r2='ROS-2-Forschung & Simulation',r2d='Geplante Robotikexperimente mit reproduzierbaren Tests und Messwerten entwickeln.',connect='Kontakt aufnehmen',contacttext='Interesse an einer Zusammenarbeit? Kontaktieren Sie mich für berufliche Möglichkeiten, technische Kooperationen und den Austausch über Projekte.',back='Zurück zu den Projekten',problem='Problemstellung',approach='Technischer Ansatz',quality='Validierung und Grenzen',next='Nächste Schritte',toggle='Farbschema wechseln',updated='Öffentliche Repository-Aktivität',skip='Zum Inhalt springen',footer='Für kontinuierliches Lernen.')}
shapes={'software':'<rect x="42" y="5" width="76" height="64" rx="9"/><path d="M52 18h56M60 29l-9 8 9 8m40-16 9 8-9 8m-15-19-10 23"/><circle cx="80" cy="60" r="2"/>','devops':'<rect x="4" y="21" width="40" height="32" rx="5"/><rect x="60" y="21" width="40" height="32" rx="5"/><rect x="116" y="21" width="40" height="32" rx="5"/><path d="M44 37h16m40 0h16M17 36l5 5 9-11m42 6 5 5 9-11m42 6 5 5 9-11M24 54v12h112V54"/>','ai':'<circle cx="80" cy="37" r="19"/><circle cx="18" cy="15" r="6"/><circle cx="142" cy="15" r="6"/><circle cx="18" cy="59" r="6"/><circle cx="142" cy="59" r="6"/><path d="M24 17l38 13m74-13-38 13M24 57l38-13m74 13L98 44M70 37h5l4-9 5 17 4-8h5"/>','embedded':'<path d="M60 8 15 68h130L100 8zM70 8 55 68m35-60 15 60M80 8v12m0 10v12m0 10v16"/><rect x="93" y="34" width="22" height="18" rx="3"/><rect x="38" y="45" width="20" height="15" rx="3"/>'}
media={"adas":[["adas-clear.webp","Clear-road lane detection","Spurerkennung bei freier Strecke"],["adas-stop.webp","Obstacle warning during the held-stop test","Hinderniswarnung während des Stopptests"]],"localmedia":[["localmedia-home.png","Android home screen with generated test audio","Android-Startseite mit generiertem Testaudio"],["localmedia-cassette.png","Retro cassette player using a generated test tone","Retro-Kassettenspieler mit generiertem Testton"]]}
diagrams={"mockmcqexam":["PDF","Parser","Room","Score"],"health-monitor":["Client","Network","Flask API","Health"],"local-ai":["Voice / PWA","Local LLM","RAG / memory","Tools"],"api-port-detector":["Ports","Processes","HTTP probe","Report"],"ros2-validation":["YAML","CLI","ROS topics","rosbag2"],"pytest-automation":["Given","When","Then","JUnit"],"resnet":["Image","Residual CNN","Pooling","Class"],"adaptive-copter":["Sensors","Health check","State estimate","Navigation"],"underwater-navigation":["IMU / DVL","Depth / sonar","Fusion","Path following"],"mars-navigation":["Terrain","Perception","Localization","Traverse"],"lidar-camera-perception":["Camera / LiDAR","Calibration","3D fusion","RViz2 / BEV"],"ros-perception-toolkit":["ROS sensors","Adapters","Perception","Nav2"],"rips":["ROS telemetry","Invariants","Risk signal","Incident log"],"robot-validation-next":["Test spec","Trajectory","Telemetry","Verdict"]}
def visual(p,lang,detail=False):
    base=('../' if detail else '')+('../' if lang=='de' else '')
    items=media.get(p['id'])
    if items:
        if not detail:
            name,en,de=items[1 if p['id']=='localmedia' else 0]
            return f'<div class="visual screenshot-cover"><img loading="lazy" width="640" height="384" src="{base}assets/projects/{name}" alt="{esc(en if lang=="en" else de,quote=True)}"></div>'
        figures=[]
        for name,en,de in items:
            caption=en if lang=='en' else de
            src=base+'assets/projects/'+name
            figures.append(f'<figure><a href="{src}"><img loading="lazy" src="{src}" alt="{esc(caption,quote=True)}"></a><figcaption>{esc(caption)}</figcaption></figure>')
        heading='Actual project screenshots' if lang=='en' else 'Original-Projektbilder'
        return f'<section class="project-gallery"><h2>{heading}</h2><div class="gallery-grid {"mobile-gallery" if p["id"]=="localmedia" else ""}">{"".join(figures)}</div></section>'
    stages=p[lang].get('diagram') or diagrams[p['id']]
    boxes=[]
    for i,label in enumerate(stages):
        x=12+i*157
        boxes.append(f'<rect x="{x}" y="67" width="137" height="65" rx="10" fill="#1c3046" stroke="#78d9c0" stroke-width="1.2"/><circle cx="{x+15}" cy="82" r="3" fill="#78d9c0"/><text x="{x+68.5}" y="106" fill="#eef7ff" text-anchor="middle" font-size="13" font-family="system-ui,sans-serif">{esc(label)}</text>')
        if i<3: boxes.append(f'<path d="M{x+137} 99h20m-5-5 5 5-5 5" fill="none" stroke="#8cb9fc" stroke-width="1.5"/>')
    label=('Proposed architecture' if p['status']=='planned' else 'Architecture illustration') if lang=='en' else ('Geplante Architektur' if p['status']=='planned' else 'Architekturskizze')
    diagram=f'<svg viewBox="0 0 640 190" role="img" aria-label="{esc(label,quote=True)}" xmlns="http://www.w3.org/2000/svg"><rect width="640" height="190" fill="#142233"/><text x="18" y="34" fill="#9db6ca" font-size="13" font-family="system-ui,sans-serif">{esc(label.upper())}</text>{"".join(boxes)}<path d="M12 155h608" stroke="#34536b" stroke-dasharray="4 6"/></svg>'
    return f'<div class="visual architecture-visual">{diagram}</div>'

def tags(p):return '<div class="tags">'+''.join(f'<span class="tag">{esc(x)}</span>' for x in p['stack'])+'</div>'
def status(p,t):return f'<span class="status {p["status"]}">• {t[p["status"]]}</span>'
def card(p,t,lang):
 repo=p.get('repo');link=f'<a href="{gh}/{repo}">{(t["source"] + (" (access required)" if lang=="en" else " (Zugriff erforderlich)")) if p.get("private") else t["source"]} ↗</a>' if repo else ''
 meta=f'<div class="meta">{t["updated"]}: {esc(metadata[repo])}</div>' if metadata.get(repo) else ''
 return f'<article class="project" data-project data-category="{p["category"]}" data-status="{p["status"]}">{visual(p,lang)}<div class="project-body">{status(p,t)}<h3><a href="projects/{p["id"]}.html">{esc(p["name"])}</a></h3><p>{esc(p[lang]["summary"])}</p>{tags(p)}<div class="links"><a href="projects/{p["id"]}.html">{t["case"]} →</a>{link}</div>{meta}</div></article>'
def shell(lang,title,description,body,detail=None):
 t=T[lang];base=('../' if detail else '')+('../' if lang=='de' else '');home='../index.html' if detail else 'index.html';path=('de/' if lang=='de' else '')+('projects/'+detail+'.html' if detail else 'index.html');other=('' if lang=='de' else 'de/')+('projects/'+detail+'.html' if detail else 'index.html');switch=base+other
 nav=''.join(f'<a href="{home}#{k}">{t[k]}</a>' for k in ['projects','experience','education','skills','contact'])
 return f'''<!doctype html><html lang="{lang}" data-theme="dark"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)} | Koushik Varma</title><meta name="description" content="{esc(description,quote=True)}"><meta name="theme-color" content="#0b1119"><link rel="canonical" href="{url}/{path}"><link rel="alternate" hreflang="{'en' if lang=='de' else 'de'}" href="{url}/{other}"><link rel="icon" href="{base}assets/icon.svg" type="image/svg+xml"><link rel="stylesheet" href="{base}assets/style.css"><script defer src="{base}assets/app.js"></script></head><body><a class="skip" href="#main">{t['skip']}</a><header><div class="wrap nav"><a class="brand" href="{home}">KV<span>.</span>engineering</a><nav aria-label="Navigation">{nav}</nav><div class="controls"><a class="small" href="{switch}" hreflang="{'en' if lang=='de' else 'de'}">{'EN' if lang=='de' else 'DE'}</a><button class="small" data-theme-toggle aria-label="{t['toggle']}" aria-pressed="false">☀</button></div></div></header><main class="wrap" id="main">{body}</main><footer class="footer"><div class="wrap">© Koushik Varma · {t['footer']}</div></footer></body></html>'''
experience_data=json.loads((R/'experience.json').read_text(encoding='utf8'))
def experience_html(lang):
    cards=[]
    months={'en':['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],'de':['Jan.','Feb.','März','Apr.','Mai','Juni','Juli','Aug.','Sept.','Okt.','Nov.','Dez.']}
    def date_label(value):
        if not value:return 'Present' if lang=='en' else 'Heute'
        year,month=value.split('-')
        return months[lang][int(month)-1]+' '+year
    for item in experience_data:
        data=item[lang]
        client=f'<p class="experience-client">{("Client" if lang=="en" else "Kunde")}: {esc(item["client"])}</p>' if item.get('client') else ''
        dates=date_label(item['start'])+' – '+date_label(item['end'])
        impact=''.join(f'<div class="experience-metric"><strong>{esc(x["value"])}</strong><span>{esc(x[lang])}</span></div>' for x in item['impact'])
        groups=''.join(f'<section class="responsibility-group"><h4>{esc(title)}</h4><ul>'+''.join(f'<li>{esc(point)}</li>' for point in points)+'</ul></section>' for title,points in data['groups'])
        stack=''.join(f'<span class="tag">{esc(s)}</span>' for s in item['stack'])
        current=f'<span class="current-role">{("Current role" if lang=="en" else "Aktuelle Position")}</span>' if item['end'] is None else ''
        cards.append(f'<article class="panel experience-role" id="experience-{item["id"]}"><div class="experience-header"><div><div class="eyebrow">{esc(item["company"])}</div><h3>{esc(item["role"])}</h3>{client}</div><div class="experience-meta">{current} <span class="experience-date">{esc(dates)}</span> <span class="experience-location">{esc(item["location"][lang])}</span></div></div><p class="experience-summary">{esc(data["summary"])}</p><div class="experience-impact">{impact}</div><h4 class="responsibilities-title">{("Responsibilities & contributions" if lang=="en" else "Aufgaben und Beiträge")}</h4><div class="responsibility-grid">{groups}</div><h4 class="responsibilities-title">{("Technology stack" if lang=="en" else "Technologien")}</h4><div class="tags experience-tags">{stack}</div></article>')
    return ''.join(cards)

skill_data=json.loads((R/'skills.json').read_text(encoding='utf8'))
def skill_html(lang):
    context_labels={'professional':('Professional experience','Berufserfahrung'),'project':('Project experience','Projekterfahrung'),'mixed':('Professional & project exposure','Berufs- und Projekterfahrung')}
    lidx=0 if lang=='en' else 1
    employers={'philips':'Philips / LTTS','innofarming':'Innofarming','wipro':'Wipro'}
    filters=[('all','All skills','Alle Kenntnisse'),('professional','Professional','Berufserfahrung'),('project','Projects','Projekte')]
    controls=''.join(f'<button type="button" class="filter skill-filter" data-skill-filter="{key}" aria-pressed="{str(key=="all").lower()}">{en if lang=="en" else de}</button>' for key,en,de in filters)
    hint='Search tools, technologies or engineering areas' if lang=='en' else 'Werkzeuge, Technologien oder Fachbereiche suchen'
    search=f'<div class="skill-controls"><label class="skill-search"><span>{hint}</span><input type="search" id="skill-search" placeholder="{("e.g. Python, Kubernetes, ROS" if lang=="en" else "z. B. Python, Kubernetes, ROS")}" autocomplete="off"></label><div class="filters skill-filters" role="group" aria-label="{("Filter skills" if lang=="en" else "Kenntnisse filtern")}">{controls}</div><p class="note" aria-live="polite" data-skill-count>{len(skill_data)} / {len(skill_data)}</p></div>'
    cards=[]
    for item in skill_data:
        tags=''.join(f'<span class="tag">{esc(s)}</span>' for s in item['skills'])
        links=[f'<a href="#experience-{key}">{employers[key]}</a>' for key in item['evidence']]
        if item.get('project'):
            links.append(f'<a href="projects/{item["project"]}.html">{("Project case study" if lang=="en" else "Projektbeschreibung")} ↗</a>')
        context=context_labels[item['context']][lidx]
        reference='<div class="skill-evidence">'+' · '.join(links)+'</div>' if links else ''
        cards.append(f'<article class="panel skill-card" data-skill-card data-skill-context="{item["context"]}"><p class="skill-context">{context}</p><h3>{esc(item[lang])}</h3><p>{esc(item["desc"][lang])}</p><div class="tags skill-tags">{tags}</div>{reference}</article>')
    return search+'<div class="skill-grid skills-catalogue">'+''.join(cards)+'</div>'

education_data=json.loads((R/'education.json').read_text(encoding='utf8'))
def education_html(lang):
    cards=[]
    for item in education_data:
        tags=''.join(f'<span class="tag">{esc(s)}</span>' for s in item['areas'][lang])
        cards.append(f'<article class="panel education-card" id="education-{item["id"]}"><div class="education-header"><div><div class="eyebrow">{esc(item["institution"])}</div><h3>{esc(item["degree"][lang])}</h3></div></div><p class="education-meta">{esc(item["period"][lang])}</p><p class="education-meta">{esc(item["location"][lang])}</p><h4>{("Thesis" if lang=="en" else "Abschlussarbeit")}</h4><p class="education-thesis">{esc(item["thesis"][lang])}</p><div class="tags education-tags">{tags}</div></article>')
    return ''.join(cards)

# Order the derived statuses, not the curated base states, after each refresh.
priority={'active': 0, 'analysing': 1, 'completed': 3}
visible_projects=sorted((p for p in projects if p['status']!='planned'), key=lambda p:priority.get(p['status'],2))
planned_projects=[p for p in projects if p['status']=='planned']

# The same revision is derived from both rendered resumes and their assets.
# When any resume content or styling changes, the print URL changes as well.
resume_inputs=(experience_data,education_data,skill_data,projects,contact_email,linkedin_url,gh,url)
resume_digest=hashlib.sha256()
for resume_lang in ('en','de'):
 resume_digest.update(render_resume(resume_lang,*resume_inputs).encode('utf8'))
for asset in ('resume.css','resume.js','resume-portrait.jpg'):
 resume_digest.update((S/'assets'/asset).read_bytes())
resume_revision=resume_digest.hexdigest()[:16]

for lang,t in T.items():
 D=S/('de' if lang=='de' else '');(D/'projects').mkdir(parents=True,exist_ok=True)
 xp=experience_html(lang)
 skills=skill_html(lang)
 filters=''.join(f'<button class="filter" data-filter="{k}" aria-pressed="{str(k=="all").lower()}">{t[k]}</button>' for k in ['all','devops','software','ai','embedded','active','analysing','documented','closed','academic','completed'])
 planned_section=(f'<details class="project-disclosure" id="planned-projects"><summary>{t["planned_section"]}</summary><div class="project-grid">{"".join(card(p,t,lang) for p in planned_projects)}</div></details>' if planned_projects else '')
 repo_list=''.join(f'<li><a href="{gh}/{esc(n)}">{esc(n)} ↗</a></li>' for n in extra)
 body=f'''<section class="hero"><div><div class="eyebrow">{t['intro']}</div><h1>{t['hi']}<br>Koushik <span>Varma.</span></h1><p class="role">{'Software Engineer' if lang=='en' else 'Softwareentwickler'}</p><p class="eyebrow">{'Robotics. Embedded systems. Test automation.' if lang=='en' else 'Robotik. Embedded Systems. Testautomatisierung.'}</p><p class="lead">{t['lead']}</p><div class="actions"><a class="btn primary" href="#projects">{t['explore']} →</a><a class="btn" href="{gh}">GitHub ↗</a><a class="btn" id="print-profile" href="resume.html?print=1&amp;v={resume_revision}">{t['profile']}</a></div></div><div class="terminal" aria-label="Engineering focus"><div class="terminal-head"><i class="dot"></i><i class="dot"></i><i class="dot"></i><span>engineering.yml</span></div><pre><b>engineer:</b> Koushik Varma
<b>focus:</b>
  - robotics &amp; computer vision
  - embedded systems &amp; control
  - automation &amp; software delivery
<b>workflow:</b>
  design → build → test → deploy
<b>inspiration:</b> &quot;I can do this, all day long&quot;</pre></div></section><section class="section" id="projects"><div class="eyebrow">{t['projects']}</div><h2>{t['section']}</h2><p class="section-intro">{t['desc']}</p><div class="filters" aria-label="Project filters">{filters}</div><p class="note" aria-live="polite" data-count>{len(visible_projects)} / {len(visible_projects)}</p><div class="project-grid" id="engineering-projects">{''.join(card(p,t,lang) for p in visible_projects)}</div>{planned_section}<details class="project-disclosure"><summary>{t['other']}</summary><p class="note">{t['otherdesc']}</p><ul class="repo-list">{repo_list}</ul><a href="{gh}?tab=repositories">GitHub ↗</a></details></section><section class="section" id="experience"><div class="eyebrow">{t['experience']}</div><h2>{t['experience']}</h2><p class="section-intro">{t['expintro']}</p><div class="experience">{xp}</div></section><section class="section" id="education"><div class="eyebrow">{t['education']}</div><h2>{t['education']}</h2><p class="section-intro">{("Academic background in mechatronics and mechanical engineering, with research in computer vision and thermal systems." if lang=="en" else "Akademischer Hintergrund in Mechatronik und Maschinenbau mit Forschung in Computer Vision und thermischen Systemen.")}</p><div class="education-grid">{education_html(lang)}</div></section><section class="section" id="skills"><div class="eyebrow">{t['skills']}</div><h2>{t['skills']}</h2><p class="section-intro">{t['sintro']}</p>{skills}</section><section class="section contact" id="contact"><div><div class="eyebrow">{t['contact']}</div><h2>{t['connect']}</h2><p class="section-intro">{t['contacttext']}</p><p><a href="mailto:{esc(contact_email,quote=True)}">{esc(contact_email)}</a></p></div><div class="actions"><a class="btn primary" href="mailto:{esc(contact_email,quote=True)}">{'Email me' if lang=='en' else 'E-Mail schreiben'} ↗</a><a class="btn" href="{gh}">GitHub ↗</a><a class="btn" id="linkedin-contact" href="{esc(linkedin_url,quote=True)}">LinkedIn ↗</a></div></section>'''
 (D/'index.html').write_text(shell(lang,t['intro'],t['lead'],body),encoding='utf8')
 (D/'resume.html').write_text(render_resume(lang,*resume_inputs,revision=resume_revision),encoding='utf8')
 for p in projects:
  info=p[lang];repo=p.get('repo');link=f'<a class="btn primary" href="{gh}/{repo}">{(t["source"] + (" (access required)" if lang=="en" else " (Zugriff erforderlich)")) if p.get("private") else t["source"]} ↗</a>' if repo else ''
  body=f'<article class="detail"><a class="back" href="../index.html#projects">← {t["back"]}</a><div class="eyebrow">{t[p["category"]]}</div><h1>{esc(p["name"])}</h1>{status(p,t)}<p class="lead">{esc(info["summary"])}</p>{tags(p)}<div class="actions">{link}</div>{visual(p,lang,True)}'+''.join(f'<section class="panel"><h2>{esc(info.get(k+'_title',t[k]))}</h2><p>{esc(info[k])}</p></section>' for k in ['problem','approach','quality','next'])+'</article>'
  (D/'projects'/f'{p["id"]}.html').write_text(shell(lang,p['name'],info['summary'],body,p['id']),encoding='utf8')
(S/'.nojekyll').touch()
(S/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {url}/sitemap.xml\n')
(S/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{url}/{f.relative_to(S).as_posix()}</loc></url>' for f in sorted(S.rglob('*.html')) if f.name!='resume.html')+'</urlset>',encoding='utf8')
print(f'Generated {len(list(S.rglob("*.html")))} HTML pages')

