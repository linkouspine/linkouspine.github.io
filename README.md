# Linkou Spine Division

Bilingual static website for the Spine Division, Department of Orthopaedic Surgery, Linkou Chang Gung Memorial Hospital.

林口長庚紀念醫院骨科部脊椎科中英文網站。

Future domain: [linkouspine.com](https://linkouspine.com)

## Preview locally

```bash
python3 -m http.server 8000
```

Open `http://127.0.0.1:8000/` for Chinese and `http://127.0.0.1:8000/en/` for English.

## GitHub Pages

This repository is plain HTML, CSS, JavaScript, images and fonts. No build step is required.

1. Publish from the repository root.
2. Keep the `.nojekyll` file so GitHub Pages serves the files as they are.
3. After the custom domain is connected, add a `CNAME` file containing `linkouspine.com` and enable HTTPS.

Chinese pages live at `/`, `/about/`, `/team/` and the matching paths. English pages live under `/en/`.

## Editing

- Page text is in the HTML files.
- Shared layout styles are in `css/site.css`.
- `scripts/build_site.py` can regenerate the HTML. Running it overwrites manual HTML edits.
- Chinese webfonts are subset to the characters currently used. If new Chinese text is added, either regenerate the subset or replace the font files with a fuller Noto Sans TC set.

## Content notes for the prototype

- Every physician uses the same card format.
- Missing portraits and unpublished representative papers are marked as to be added.
- Fellowship and visiting inquiries use the division email, shown as a mailto link.
- The Research pages list the division publications, newest first, with search and filters by year and physician.
- External links are Chang Gung online registration, DOI links, and PubMed links for papers that have no DOI.

Website design: Allison Tsai
