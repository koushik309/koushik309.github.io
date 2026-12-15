"""Render the two A4 résumés in headless Chrome and verify ATS-readable PDFs."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import fitz

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "resume-print-qa"
OUT.mkdir(exist_ok=True)
chrome = next((p for name in ("google-chrome", "chromium", "chromium-browser") if (p := shutil.which(name))), None)
if not chrome:
    raise SystemExit("A Chromium-based browser is required for résumé print verification.")

def command(args):
    return subprocess.run(args, check=True, capture_output=True, text=True, timeout=90).stdout

for lang, prefix, required in (
    ("en", "", ("Professional Summary", "Professional Experience", "Technical Skills", "Education", "Selected Projects", "Languages")),
    ("de", "de/", ("Kurzprofil", "Berufserfahrung", "Technische Kenntnisse", "Ausbildung", "Ausgewählte Projekte", "Sprachen")),
):
    pdf = OUT / f"Koushik_Varma_Resume_{lang}.pdf"
    with tempfile.TemporaryDirectory() as profile:
        command([chrome, "--headless", "--no-sandbox", "--disable-dev-shm-usage",
                 f"--user-data-dir={profile}", "--no-pdf-header-footer",
                 f"--print-to-pdf={pdf}", (ROOT / "site" / prefix / "resume.html").as_uri()])
    assert pdf.exists() and pdf.stat().st_size > 0, lang
    with fitz.open(pdf) as doc:
        fragments = [page.get_text() for page in doc]
        page_sizes = [(page.rect.width, page.rect.height) for page in doc]
        image_count = sum(len(page.get_images(full=True)) for page in doc)
        pages = len(doc)
        uri_links = {link.get('uri', '').rstrip('/') for page in doc for link in page.get_links() if link.get('uri')}
        for index, page in enumerate(doc, 1):
            page.get_pixmap(matrix=fitz.Matrix(1.1, 1.1)).save(OUT / f"{lang}-page-{index}.png")
    normalized = " ".join(" ".join(fragments).split())
    roles = ("DevOps and Automation Engineer", "Embedded Software Developer", "Project Engineer / Full Stack Developer") if lang == "en" else ("DevOps- und Automatisierungsingenieur", "Entwickler für eingebettete Systeme", "Projektingenieur / Full-Stack-Entwickler")
    for value in (*required, *roles, "Koushik Varma",
                  "Larsen & Toubro Technology Services", "Philips Medical Systems", "Innofarming",
                  "Wipro", "Vardhaman College of Engineering", "RAG", "koushikvarmaa0309@gmail.com"):
        assert value in normalized, (lang, value)
    for label in ("GitHub", "LinkedIn", "Portfolio"):
        assert label in normalized, (lang, label)
    assert {"https://github.com/koushik309", "https://www.linkedin.com/in/koushik-varma-chittari-vuddanti", "https://koushik309.github.io"} <= uri_links, (lang, uri_links)
    assert ("German: B2–C1 (CEFR)" if lang == "en" else "Deutsch: B2–C1 (GER)") in normalized, lang
    if lang == "de":
        for value in ("Modulare Architektur", "Verteilte Dienste", "Modultests", "Fortgeschrittenes SQL", "Vektordatenbanken", "Bildklassifikation", "ROS-ADAS – Spurerkennung und Bremssimulation"):
            assert value in normalized, (lang, value)
        for value in ("DevOps and Automation Engineer", "Embedded Software Developer", "Project Engineer / Full Stack Developer", "Modular architecture", "Unit testing", "Vector databases", "Lane Detection & Braking Simulation"):
            assert value not in normalized, (lang, value)
    # Headings remain in reading order and each page contains actual text.
    heading_positions = [normalized.index(value) for value in required]
    assert heading_positions == sorted(heading_positions), lang
    page_words = [len(page.split()) for page in fragments]
    print(f"{lang} text words per printed page: {page_words}", flush=True)
    assert all(words > 12 for words in page_words), (lang, "empty or orphan page", page_words)
    assert image_count == (1 if lang == "de" else 0), (lang, image_count)
    assert pages == len(fragments), (lang, "blank page")
    assert all(abs(w - 595.28) < 2 and abs(h - 841.89) < 2 for w, h in page_sizes), (lang, page_sizes)
    print(f"Verified {lang}: {pages} A4 PDF page(s), {len(normalized.split())} selectable words, {image_count} photograph(s)")
