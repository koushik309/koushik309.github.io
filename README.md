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
- The scheduled Monday rebuild refreshes public repository activity dates from the GitHub API. It does not rewrite descriptions or infer project completion.
- For a new project or milestone, edit projects.json (both en and de), set a curated status, and add any approved images under site/assets/projects/. New projects also need a visual definition in scripts/build.py and an updated expected page count in scripts/check.py. The build generates the project detail pages from the data.
- Update experience.json, education.json or skills.json for career, academic or skills changes.
- Private repository metadata is deliberately not fetched by the public build. Share only approved descriptions, screenshots and verified results. Never publish private source, tokens or confidential employer data.
- Use the workflow's manual dispatch for an on-demand refresh. Check the Actions deployment result before sharing newly updated content.
