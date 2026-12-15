"""Generate a single-column, text-first résumé from the public portfolio data."""
from html import escape

LANG = {
    "en": {
        "title": "Koushik Varma - Resume", "role": "Software Engineer",
        "back": "Back to portfolio", "print": "Print / Save as PDF", "other": "Deutsch",
        "summary_title": "Professional Summary", "experience": "Professional Experience",
        "skills": "Technical Skills", "education": "Education", "projects": "Selected Projects",
        "languages": "Languages", "client": "Client", "present": "Present", "thesis": "Thesis",
        "summary": "Software engineer with 6+ years of professional experience in DevOps, software automation, embedded systems, robotics, data engineering and applied AI. Develops Python and C/C++ software, scalable CI/CD workflows, monitoring and connected services. Experienced in physical robotic hardware, computer vision, cloud deployment, technical design and component ownership.",
        "language_text": "English: B2 (CEFR); German: B2–C1 (CEFR); Telugu: native; Hindi: proficient.",
        "months": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    },
    "de": {
        "title": "Koushik Varma - Lebenslauf", "role": "Softwareentwickler",
        "back": "Zum Portfolio", "print": "Drucken / Als PDF speichern", "other": "Englisch",
        "summary_title": "Kurzprofil", "experience": "Berufserfahrung",
        "skills": "Technische Kenntnisse", "education": "Ausbildung", "projects": "Ausgewählte Projekte",
        "languages": "Sprachen", "client": "Kunde", "present": "Heute", "thesis": "Abschlussarbeit",
        "summary": "Softwareentwickler mit mehr als sechs Jahren Berufserfahrung in DevOps, Softwareautomatisierung, eingebetteten Systemen, Robotik, Datenverarbeitung und angewandter künstlicher Intelligenz. Schwerpunkte sind die Entwicklung mit Python und C/C++, durchgängige CI/CD-Prozesse, Systemüberwachung und vernetzte Dienste. Erfahrung in der Integration realer Roboter, maschineller Bildverarbeitung, Cloud-Bereitstellung, technischem Entwurf und Komponentenverantwortung.",
        "language_text": "Deutsch: B2–C1 (GER); Englisch: B2 (GER); Telugu: Muttersprache; Hindi: gute Kenntnisse.",
        "months": ["Jan.", "Feb.", "März", "Apr.", "Mai", "Juni", "Juli", "Aug.", "Sept.", "Okt.", "Nov.", "Dez."],
    },
}

# Include the first responsibility from every group, plus additional key
# responsibilities. New roles/groups remain included without a separate CV file.
EXTRA_HIGHLIGHTS = {
    "philips": {(1, 1), (2, 1), (3, 2), (4, 1)},
    "innofarming": {(0, 1), (3, 1), (4, 1)},
    "wipro": {(1, 1)},
}
# Technical categories are consolidated for a concise, readable, text-only CV.
SKILL_GROUPS = [
    (("programming", "integration"), ("Programming & APIs", "Programmierung & Schnittstellen"), 7),
    (("delivery", "cloud"), ("DevOps & Cloud", "DevOps und Cloud-Infrastruktur"), 9),
    (("test", "reliability"), ("Testing & Reliability", "Tests & Zuverlässigkeit"), 7),
    (("embedded", "robotics"), ("Embedded & Robotics", "Eingebettete Systeme und Robotik"), 12),
    (("data", "ai"), ("Data Engineering & AI", "Datenverarbeitung und KI"), 8),
    (("vision", "security"), ("Vision, ML & Security", "Bildverarbeitung, maschinelles Lernen und Sicherheit"), 7),
    (("frontend", "leadership"), ("Application Development & Ownership", "Anwendungsentwicklung & Verantwortung"), 5),
]
PROJECT_IDS = ("adas", "adaptive-copter", "health-monitor", "api-port-detector")

def fmt_date(value, tr):
    if not value:
        return tr["present"]
    year, month = value.split("-")
    return f'{tr["months"][int(month)-1]} {year}'

def render_resume(lang, experience, education, skills, projects, email, linkedin, github, portfolio, revision=None):
    tr = LANG[lang]
    e = escape
    base = "../" if lang == "de" else ""
    version = f"?v={revision}" if revision else ""
    other_url = ("../resume.html" if lang == "de" else "de/resume.html") + version
    photo = f'<img class="resume-portrait" src="{base}assets/resume-portrait.jpg{version}" alt="Bewerbungsfoto von Koushik Varma" width="512" height="520">' if lang == "de" else ""
    roles = []
    for item in sorted(experience, key=lambda x: x["start"], reverse=True):
        group_points = item[lang]["groups"]
        extra = EXTRA_HIGHLIGHTS.get(item["id"], set())
        points = [p for gi, (_, vals) in enumerate(group_points) for pi, p in enumerate(vals) if pi == 0 or (gi, pi) in extra]
        dates = fmt_date(item["start"], tr) + " – " + fmt_date(item["end"], tr)
        client = f' | {tr["client"]}: {e(item["client"])}' if item.get("client") else ""
        bullets = "".join(f"<li>{e(p)}</li>" for p in points)
        # Existing verified achievements are retained, without decorative badges.
        impact = "; ".join(f'{e(x["value"])} {e(x[lang])}' for x in item.get("impact", []))
        achievement = f'<p class="resume-achievement">{impact}</p>' if impact else ""
        roles.append(f'<article class="resume-role" id="resume-role-{e(item["id"])}"><h3>{e(item["role_de"] if lang == "de" else item["role"])}</h3><p class="role-meta">{e(item["company"])}{client} | {e(item["location"][lang])} | {e(dates)}</p>{achievement}<ul>{bullets}</ul></article>')
    skill_key = "skills_de" if lang == "de" else "skills"
    skill_by_id = {s["id"]: s for s in skills}
    skill_rows = []
    used = set()
    for ids, labels, limit in SKILL_GROUPS:
        terms = []
        for key in ids:
            if key in skill_by_id:
                used.add(key)
                terms.extend(skill_by_id[key][skill_key][:limit])
        if terms:
            skill_rows.append(f'<p><strong>{e(labels[lang == "de"])}:</strong> {e(", ".join(dict.fromkeys(terms)))}</p>')
    for s in skills:
        if s["id"] not in used:
            skill_rows.append(f'<p><strong>{e(s[lang])}:</strong> {e(", ".join(s[skill_key]))}</p>')
    academics = []
    for item in education:
        academics.append(f'<article class="resume-degree" id="resume-education-{e(item["id"])}"><h3>{e(item["degree"][lang])}</h3><p class="role-meta">{e(item["institution"])} | {e(item["location"][lang])} | {e(item["period"][lang])}</p><p><strong>{tr["thesis"]}:</strong> {e(item["thesis"][lang])}</p></article>')
    project_by_id = {p["id"]: p for p in projects}
    selected = []
    for key in PROJECT_IDS:
        p = project_by_id.get(key)
        if p and p["status"] not in ("planned", "closed"):
            selected.append(f'<li><strong><a href="projects/{e(p["id"])}.html">{e(p["name_de"] if lang == "de" else p["name"])}</a>:</strong> {e(p[lang]["summary"])}</li>')
    project_section = f'<section id="resume-projects"><h2>{tr["projects"]}</h2><ul>{"".join(selected)}</ul></section>' if selected else ""
    # Public contact details only. Phone numbers and street addresses from private
    # application documents are deliberately not copied to a public website.
    return f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex, follow">
  <title>{tr["title"]}</title>
  <link rel="stylesheet" href="{base}assets/resume.css{version}">
  <script defer src="{base}assets/resume.js{version}"></script>
</head>
<body>
  <div class="resume-toolbar">
    <a href="index.html">{tr["back"]}</a>
    <a href="{other_url}" hreflang="{"en" if lang == "de" else "de"}">{tr["other"]}</a>
    <button type="button" id="print-resume">{tr["print"]}</button>
  </div>
  <main id="main" class="resume">
    <div class="resume-header{" with-portrait" if photo else ""}">
      <h1>Koushik Varma</h1>
      <p class="resume-headline">{tr["role"]}</p>
      <p class="resume-contact"><a href="mailto:{e(email, quote=True)}">{e(email)}</a> | <a id="resume-link-github" href="{e(github, quote=True)}">GitHub</a> | <a id="resume-link-linkedin" href="{e(linkedin, quote=True)}">LinkedIn</a> | <a id="resume-link-portfolio" href="{e(portfolio, quote=True)}">Portfolio</a></p>
      {photo}
    </div>
    <section id="resume-summary"><h2>{tr["summary_title"]}</h2><p>{tr["summary"]}</p></section>
    <section id="resume-experience"><h2>{tr["experience"]}</h2>{"".join(roles)}</section>
    <section id="resume-skills"><h2>{tr["skills"]}</h2>{"".join(skill_rows)}</section>
    <section id="resume-education"><h2>{tr["education"]}</h2>{"".join(academics)}</section>
    {project_section}
    <section id="resume-languages"><h2>{tr["languages"]}</h2><p>{tr["language_text"]}</p></section>
  </main>
</body>
</html>'''
