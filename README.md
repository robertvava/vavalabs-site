# vavalabs-site

Public VavaLabs website, served by GitHub Pages at https://vavalabs.co.uk.

- `content/`: Markdown sources. `PRIVACY.md`, `TERMS.md` and `EULA.md` are copied from `robertvava/texpa` `legal/`.
- `templates/page.html`, `style.css`: shared layout.
- `build.py`: renders `content/` and the home/Texpa pages into the repository root (`pip install markdown`, then `python3 build.py`). Commit the generated HTML.

Set `EFFECTIVE_DATE` in `build.py` when the legal documents change.
