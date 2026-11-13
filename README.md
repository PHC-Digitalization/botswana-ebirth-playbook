# Botswana eBirth Implementation Playbook

The implementation playbook for electronic birth notification and registration (e-Birth) in Botswana. It sets out how the Ministry of Health (MoH) and the Ministry of Labour and Home Affairs (MLHA) will build and pilot e-Birth, from preparation in November 2026 to a controlled pilot in February 2027.

**Status:** version 0.3, working draft for MoH and MLHA review.

The content is written in Markdown and published as a website with [GitBook](https://www.gitbook.com). A Word version is in `docs/.gitbook/assets/`.

## What is inside

| Group | Pages |
| --- | --- |
| Overview | About this playbook · Executive summary |
| Getting ready | Where Botswana starts · Readiness checks and decision gates · The new birth notification process |
| Systems and design | How the systems connect · Design options A, B and C · Recommended design · One child, three numbers · Gaps to close |
| Plan of work | Sprint plan (close-out and Sprints 0–6) · Timeline and critical path · Who does what · Risks |
| Results and next steps | Measuring success · After the pilot |
| Appendices | Tests of success · Open items · Policy conditions · Glossary |

## Repository layout

```
.
├── .gitbook.yaml            GitBook Git Sync settings (points GitBook at docs/)
├── docs/                    The book: one Markdown file per page
│   ├── README.md            Home page
│   ├── SUMMARY.md           Table of contents and navigation
│   ├── how-systems-connect/ Section 4 and its sub-pages
│   ├── sprint-plan/         Section 5 and one page per sprint
│   ├── appendices/
│   └── .gitbook/assets/     Diagrams and the Word version
├── tools/
│   ├── build_preview.py     Builds a local preview site (Python 3, no packages needed)
│   └── preview_template.html
├── .github/workflows/
│   └── preview.yml          Optional: publishes the preview to GitHub Pages
├── CHANGELOG.md
├── CONTRIBUTING.md
└── LICENSE
```

## Publish on GitBook

1. **Create the GitHub repository.** On GitHub, create an empty repository (for example `botswana-ebirth-playbook`), then upload this folder:

   ```bash
   cd botswana-ebirth-playbook
   git init -b main
   git add .
   git commit -m "Botswana eBirth playbook v0.3"
   git remote add origin https://github.com/<your-org>/botswana-ebirth-playbook.git
   git push -u origin main
   ```

2. **Create a GitBook space.** In GitBook, create a new space, for example *Botswana eBirth Playbook*.
3. **Turn on Git Sync.** In the space, open **Configure → GitHub Sync**, install the GitBook GitHub app for your organisation, and choose this repository and the `main` branch.
4. **Choose the direction.** Pick **GitHub → GitBook** for the first sync so GitBook imports the content. GitBook reads `.gitbook.yaml` and builds the book from `docs/`.
5. **Publish.** Check the navigation matches `docs/SUMMARY.md`, then publish the space (public, or shared with the team only).

After this, edits in GitBook are committed back to GitHub, and changes merged on GitHub appear in GitBook.

## Preview locally

```bash
python3 tools/build_preview.py
```

Open `site/index.html` in a browser. The preview has the same navigation as GitBook, renders callouts, figures and status colours, and includes search. It loads the Markdown renderer from a public CDN, so it needs an internet connection.

To publish the preview on GitHub Pages as well, go to **Settings → Pages**, set **Source** to **GitHub Actions**, and push to `main`. This is optional; GitBook is the main site.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). In short: work on a branch, keep the plain-language style, update `docs/SUMMARY.md` when you add a page, and open a pull request for review.

## License

Content: [CC BY-SA 4.0](LICENSE). Scripts in `tools/` and `.github/`: MIT. The ministries should confirm the licence before the repository is made public.
