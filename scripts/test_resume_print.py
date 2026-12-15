"""Render the two A4 résumés in headless Chrome and verify ATS-readable PDFs."""
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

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
    raw = command(["pdftotext", "-layout", str(pdf), "-"])
    normalized = " ".join(raw.split())
    for value in (*required, "Koushik Varma", "DevOps and Automation Engineer",
                  "Embedded Software Developer", "Project Engineer / Full Stack Developer",
                  "Larsen & Toubro Technology Services", "Philips Medical Systems", "Innofarming",
                  "Wipro", "Vardhaman College of Engineering", "RAG", "koushikvarmaa0309@gmail.com"):
        assert value in normalized, (lang, value)
    # Headings remain in reading order and each page contains actual text.
    heading_positions = [normalized.index(value) for value in required]
    assert heading_positions == sorted(heading_positions), lang
    fragments = [page for page in raw.split("\f") if page.strip()]
    page_words = [len(page.split()) for page in fragments]
    print(f"{lang} text words per printed page: {page_words}", flush=True)
    assert all(words > 12 for words in page_words), (lang, "empty or orphan page", page_words)
    images = command(["pdfimages", "-list", str(pdf)])
    image_rows = [line for line in images.splitlines() if re.match(r"\s*\d+\s+\d+\s+image\b", line)]
    assert len(image_rows) == (1 if lang == "de" else 0), (lang, images)
    info = command(["pdfinfo", str(pdf)])
    pages = int(re.search(r"^Pages:\s*(\d+)", info, re.M).group(1))
    assert pages == len(fragments), (lang, "blank page")
    print(f"Verified {lang}: {pages} A4 PDF page(s), {len(normalized.split())} selectable words, {len(image_rows)} photograph(s)")
