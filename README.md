# Koushik Varma — Engineering Portfolio

Bilingual static engineering portfolio. No runtime dependencies, trackers or paid services.

- Live website (after Pages deployment): https://koushik309.github.io
- German: https://koushik309.github.io/de/
- Edit project descriptions, stacks and status labels in projects.json.
- Build with Python 3.12: `python scripts/build.py`
- Validate: `python scripts/check.py`
- Preview: `python -m http.server 8000 --directory site`
- GitHub Actions builds and deploys on main pushes and weekly metadata refreshes.

Curated public repositories and explicitly requested private repository links are included. Private source code, employer-confidential data and CV PDFs are not published. The owner-requested professional contact email is displayed publicly. Status is manually maintained, and planned features are not represented as completed work. Additional learning repository links do not establish authorship. Review all public-facing content before use in applications.

GitHub Pages settings: Source = GitHub Actions. If needed, manually run the Verify and deploy portfolio workflow.

## Keeping the portfolio current

- Every push to this portfolio repository's main branch automatically builds, checks and deploys the English and German site.
- The scheduled daily rebuild at 23:00 Europe/Berlin refreshes repository activity from the GitHub API. It does not rewrite descriptions or infer project completion.
- For a new project or milestone, edit projects.json (both en and de), set a curated status, and add any approved images under site/assets/projects/. New projects also need a visual definition in scripts/build.py ; scripts/check.py derives the expected pages from projects.json. The build generates the project detail pages from the data.
- Update experience.json, education.json or skills.json for career, academic or skills changes.
- Private repository activity can be fetched server-side for explicitly enrolled active projects using the optional read-only Actions secret described below. Share only approved descriptions, screenshots and verified results. Never publish private source, tokens or confidential employer data.
- Use the workflow's manual dispatch for an on-demand refresh. Check the Actions deployment result before sharing newly updated content.

## Automatic idle status

- Only projects with base status `active` are eligible. More than 48 hours since the last GitHub repository push at the latest verified check gives the display state `analysing` (Analysing issues / Problemanalyse). A fresh push returns the display state to In development. Completed, closed, planned, documented and academic statuses are unchanged.
- Public repositories use the unauthenticated GitHub repository metadata endpoint. For private active repositories, create a fine-grained GitHub personal access token restricted to the enrolled repositories (currently LocalMedia), with read-only Metadata permission. Add it to the portfolio repository's Settings → Secrets and variables → Actions as `PORTFOLIO_METADATA_TOKEN`. Do not put the token in source code or a chat. The build reads only repository metadata, not private source, and does not publish private timestamps from the API.
- If live access is unavailable, the build uses an explicitly approved activity snapshot if present and evaluates it at its original check time, not the current clock. Without either, it leaves the base state unchanged. The included LocalMedia snapshot was checked on 12 December 2026; it is not a live feed. Status is an activity signal, not a diagnosis of software defects.
- Run `python scripts/test_project_status.py` to verify the 48-hour boundary, automatic recovery, timezones and terminal states.
