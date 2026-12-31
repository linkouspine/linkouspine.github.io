# Handoff

This repository is the bilingual static site for the Spine Division, Department of Orthopaedic Surgery, Linkou Chang Gung Memorial Hospital. It is plain HTML, CSS, JavaScript, images, and fonts. GitHub Pages can serve it with no build step. The planned domain is `linkouspine.com`.

Website design: Allison Tsai.

## Structure

| Path | Role |
|---|---|
| `index.html`, `about/`, `team/`, `procedures/`, `research/`, `fellowship/`, `fellowship/past/`, `patients/`, `contact/` | Traditional Chinese pages |
| `en/` | English pages, same paths under `/en/` |
| `css/site.css` | Shared styles |
| `js/site.js` | Mobile menu |
| `js/publications.js` | Research-page search, filters, and year-by-year loading |
| `data/publications.json` | Division publication list used by the Research pages |
| `images/portraits/` | Team portraits. `placeholder.svg` is used when a portrait is missing |
| `images/fellows/` | Past fellow and visit photos |
| `fonts/` | Inter and a subset of Noto Sans TC |
| `scripts/build_site.py` | Regenerates every HTML page from the content in that script |
| `scripts/build_publications.py` | Rebuilds `data/publications.json` from a verified publication file |
| `.nojekyll` | Tells GitHub Pages to serve the files as they are |
| `404.html` | Not-found page |

Keep every physician card in the same format. Do not add patient phone numbers or other identifiable patient data.

## Chinese and English pages

Each Chinese page has one English page with the same layout and the same images.

| Chinese | English |
|---|---|
| `/` | `/en/` |
| `/about/` | `/en/about/` |
| `/team/` | `/en/team/` |
| `/procedures/` | `/en/procedures/` |
| `/research/` | `/en/research/` |
| `/fellowship/` | `/en/fellowship/` |
| `/fellowship/past/` | `/en/fellowship/past/` |
| `/patients/` | `/en/patients/` |
| `/contact/` | `/en/contact/` |

The language switch opens the matching page. English pages are in English, except the switch label `中文`.

## Update team data

Physician records live in `DOCTORS` in `scripts/build_site.py`. Each record has Chinese and English name, title, specialties, and biography, plus an optional `photo` filename.

1. Put a web-optimized portrait in `images/portraits/`. Use the same portrait format as the other cards: about 4:5, head and shoulders, JPEG.
2. Set that filename as the doctor's `photo`.
3. Run `python3 scripts/build_site.py`. This rewrites both language versions of every page.
4. If you edit the HTML directly, change the Chinese page and the matching English page, and do not rerun the generator afterwards or it will overwrite those edits.

Representative papers are listed only for physicians who have supplied them. `CHIU_PUBS` in `scripts/build_site.py` holds the current representative list. A doctor with `"pubs": True` shows that list on the Team and Research pages.

The Chinese fonts include only the characters currently used. After adding new Chinese text, either subset the Noto Sans TC files again or replace them with a fuller Noto Sans TC set.

## Update publications

The Research pages load `data/publications.json`. The file has `count`, `doctors`, and `papers`, newest first. Each paper needs the fields already used in the file, including `authors_marked`, where a division author ends with `*`. Use a DOI when the paper has one. Use the PubMed URL only when there is no DOI. Include only verified papers. Do not add uncertain matches.

After the JSON changes, run `python3 scripts/build_site.py` so the total count on both Research pages stays correct.

To rebuild the JSON from a verified source file:

```bash
python3 scripts/build_publications.py path/to/publications.json
python3 scripts/build_site.py
```

## Preview locally

```bash
python3 -m http.server 8000
```

Open `http://127.0.0.1:8000/` for Chinese and `http://127.0.0.1:8000/en/` for English.

## Deploy on GitHub Pages

1. Put this repository in the maintainer's GitHub account.
2. Open **Settings > Pages**.
3. Set the source to **Deploy from a branch**.
4. Choose branch **main** and folder **/ (root)**. The site files are at the repository root. There is no separate output folder.
5. Save, then wait for the Pages URL to appear.

Keep `.nojekyll` in the repository root.

## Custom domain

DNS for `linkouspine.com` is managed separately on Cloudflare by the owner's assistant. Do not change those records from this repository.

The assistant's DNS plan is:

- Apex `A` records for `linkouspine.com` to the GitHub Pages addresses `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, and `185.199.111.153`
- `www` `CNAME` to `<username>.github.io`, where `<username>` is the GitHub account that hosts the Pages site

After Pages is publishing from `main`:

1. Add a file named `CNAME` in the repository root. The file contains one line: `linkouspine.com`
2. Commit and push that file to `main`.
3. In **Settings > Pages**, set the custom domain to `linkouspine.com`.
4. After DNS resolves, turn on **Enforce HTTPS**.

GitHub also adds the `CNAME` file if the custom domain is saved in Pages settings while the site is published from a branch. Keep that file on `main`.

## 中文摘要

本倉庫是林口長庚骨科部脊椎科的中英文靜態網站，放在 GitHub Pages 即可發布，不需另外建置。中文頁在根目錄，英文頁在 `/en/`，路徑一一對應，語言切換會開到同一頁。

醫師資料在 `scripts/build_site.py` 的 `DOCTORS`。人像放在 `images/portraits/`，格式與其他卡片相同。論文清單在 `data/publications.json`，研究頁會讀取這個檔案。修改後執行 `python3 scripts/build_site.py`，中英文頁會一起更新。若直接改 HTML，請同時改中文頁與對應的英文頁，且不要再執行產生器，以免覆蓋手改內容。新增中文後，需更新子集字型，或改用完整的 Noto Sans TC。

發布方式：GitHub 的 **Settings > Pages**，選擇 branch **main**、資料夾 **/ (root)**。自訂網域請在倉庫根目錄加入 `CNAME`，內容為 `linkouspine.com`。DNS 由負責人助理在 Cloudflare 另行設定：根網域 `A` 記錄指向 GitHub Pages IP，`www` 以 `CNAME` 指向 `<username>.github.io`。
