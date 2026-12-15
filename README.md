# Koushik Varma — Engineering Portfolio

Bilingual static engineering portfolio. No runtime dependencies, trackers or paid services.

- Live website (after Pages deployment): https://koushik309.github.io
- German: https://koushik309.github.io/de/
- Edit project descriptions, stacks and status labels in projects.json.
- Build with Python 3.12: `python scripts/build.py`
- Validate: `python scripts/check.py`
- Preview: `python -m http.server 8000 --directory site`
- GitHub Actions builds and deploys on main pushes and nightly activity refreshes.

Curated public repositories and explicitly requested private repository links are included. Private source code, employer-confidential data and CV PDFs are not published. The owner-requested professional contact email is displayed publicly. Completion and other terminal statuses are manually maintained; activity states can update automatically, and planned features are not represented as completed work. Additional learning repository links do not establish authorship. Review all public-facing content before use in applications.

GitHub Pages settings: Source = GitHub Actions. If needed, manually run the Verify and deploy portfolio workflow.

## Keeping the portfolio current

- Every push to this portfolio repository's main branch automatically builds, checks and deploys the English and German site.
- The scheduled daily rebuild at 23:00 Europe/Berlin refreshes repository activity from the GitHub API. It does not rewrite descriptions or infer project completion.
- For a new project or milestone, edit projects.json (both en and de), set a curated status, and add any approved images under site/assets/projects/. New projects also need a visual definition in scripts/build.py ; scripts/check.py derives the expected pages from projects.json. The build generates the project detail pages from the data.
- Update experience.json, education.json or skills.json for career, academic or skills changes.
- Private repository activity can be fetched server-side for explicitly enrolled planned and active projects using the optional read-only Actions secret described below. Share only approved descriptions, screenshots and verified results. Never publish private source, tokens or confidential employer data.
- Use the workflow's manual dispatch for an on-demand refresh. Check the Actions deployment result before sharing newly updated content.

## Automatic project status

- Every night the workflow is scheduled for 23:00 Europe/Berlin (CET in winter, CEST in summer). Actual execution may be delayed by GitHub Actions.
- Projects with base status `planned`, `active` or `analysing` and an explicitly linked GitHub repository are evaluated against the most recent commit timestamp across all pushed branches. Any verified commit starts a planned project; a commit within the last five days gives Working / In Arbeit. More than five full days (120 hours) gives Analysing issues / Problemanalyse. A later commit restores Working. This counts repository commits, including contributor and automation commits; unpushed local commits are not visible.
- The project grid is sorted after each refresh with Working first, Analysing issues next, other non-planned statuses next, and Completed last. Planned projects are shown in a separate collapsed section and automatically move into the main grid when their status changes.
- Planned projects with no repository or no commits remain Planned. To enroll a new project, add its exact repository name as `repo` in projects.json (and `"private": true` if appropriate). No unrelated repositories are enrolled automatically. Completed, closed, documented and academic states are preserved.
- Public repositories use the public GitHub API. For private planned and active repositories, restrict a fine-grained personal access token to LocalMedia, adaptive-copter-navigation and other explicitly enrolled private repositories. The commit and branch endpoints require read-only **Contents** access (Metadata read is automatic). Add or update the portfolio repository's Settings → Secrets and variables → Actions secret `PORTFOLIO_METADATA_TOKEN`. Never publish or share the token. The script reads branch and commit metadata only; private timestamps, commit messages, code and branch names are not written to the deployed site.
- When live verification is unavailable, the build uses an explicitly approved historical activity snapshot, if present, at its original check time rather than advancing its clock; otherwise it preserves the curated base state. The previously recorded LocalMedia snapshot is historical, not live. Activity status is not a diagnosis of defects or a completion claim.
- Adaptive Copter Navigation's curated status has been switched to active based on verified development work, so it does not revert to Planned if private access is temporarily unavailable.
- Run `python scripts/test_project_status.py` to test the five-day boundary, planned activation, resumed activity, terminal states, missing metadata, timezones and multiple branches.

## Printable résumé

The homepage print link opens the same-language résumé (resume.html or de/resume.html) and opens the browser print dialog once. Both pages are generated from the shared public experience, education, skills and project data, with single-column A4 print styling, selectable text, and conventional résumé headings. The German résumé includes the previously supplied professional portrait; the English résumé contains no image. Only public contact details are used, and résumé pages are marked noindex. The user can choose Save as PDF in the print dialog. Use the résumé preview's Print / Save as PDF button to print again. The main portfolio layout is unchanged.
The build also validates both print flows and renders test PDFs with Chrome in CI; their selectable text, heading order, and German-only photo policy are checked before deployment.

For the German résumé, keep `role_de` in experience.json, parallel `skills_de` lists in skills.json, and `name_de` for selected résumé projects in projects.json up to date. German prose uses professional German terminology; official product, organization and framework names remain unchanged. The build validates both language versions and the actual PDF print output.
