#!/usr/bin/env python3
"""Render Featured Procedures overview and detail pages for linkouspine.com."""

from html import escape as e, unescape
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

FEATURED_PROCEDURES = [
    {
        "slug": "spinal-infection",
        "title_zh": "脊椎感染早期清創與微創固定手術",
        "title_en": "Early Debridement and Minimally Invasive Stabilization for Spinal Infection",
        "summary_zh": "及早清除脊椎感染病灶並穩定脊柱，加速控制感染與恢復行走。",
        "summary_en": "Early debridement and stabilization to control spinal infection and restore mobility.",
        "card_image": "images/featured/spinal-infection-mis-diagram.jpg",
        "card_alt_zh": "微創經椎間孔病灶清創與經皮骨釘固定示意圖",
        "card_alt_en": "Illustration of minimally invasive transforaminal debridement and percutaneous pedicle screw fixation",
        "overview_zh": [
            "化膿性脊椎炎（脊椎感染）若僅依賴長期抗生素治療，部分病人可能因感染持續破壞椎體，導致嚴重背痛、神經壓迫或駝背變形，最終需要大規模多節段脊柱重建手術。",
            "林口長庚脊椎科強調早期診斷與及時手術評估：在病人全身狀況仍穩定時，透過後方經椎間孔路徑進行病灶清創、椎體間植骨與固定（可搭配微創通道與經皮骨釘技術），能有效降低菌量、取得確切病原培養並穩定脊柱，協助病人儘早下床活動。",
        ],
        "overview_en": [
            "When pyogenic spondylodiscitis (spinal infection) is treated with prolonged antibiotics alone, ongoing bone destruction in some patients can lead to severe pain, neurologic compression, or kyphotic deformity requiring extensive multilevel reconstruction.",
            "The Linkou Chang Gung Spine Division emphasizes early diagnosis and timely surgical evaluation. While the patient's general condition remains stable, posterior transforaminal debridement, interbody bone grafting, and stabilization—using minimally invasive tubular access and percutaneous pedicle screws when appropriate—reduces the bacterial burden, secures accurate microbiology cultures, stabilizes the spine, and supports early ambulation.",
        ],
        "indications_zh": [
            "出現神經壓迫或神經功能障礙（如下肢無力、麻木或步態不穩）。",
            "椎體骨質破壞伴隨脊椎不穩定，或已出現矢狀面後凸（駝背）變形。",
            "影像顯示較大硬膜外膿瘍或明顯椎間盤炎。",
            "難治性劇烈背痛，或經抗生素等保守治療無效（例如治療後發炎指數 CRP 與紅血球沉降速率未見下降）。",
        ],
        "indications_en": [
            "Neurologic deficits or spinal cord/nerve root compression (such as leg weakness or numbness).",
            "Spinal instability secondary to vertebral body destruction or progressive sagittal kyphotic deformity.",
            "Large epidural abscess or prominent discitis on MRI/CT.",
            "Intractable back pain or failure of conservative antibiotic therapy (such as persistently elevated CRP or ESR).",
        ],
        "procedure_zh": [
            "依核磁共振、電腦斷層與臨床檢驗評估感染範圍與脊椎穩定度，規劃合適的手術入路；早期侷限性病灶多可採單階段後方經椎間孔路徑完成。",
            "進入感染的椎間盤與椎體區域後，徹底清除壞死與感染組織（病灶清創），必要時同步進行神經減壓。",
            "術中直接採集深部組織檢體，送檢好氧與厭氧細菌培養、抗酸菌檢查與 PCR、真菌培養及病理檢驗，以提高病原菌確診率。",
            "依骨缺損範圍植入自體骨或異體骨促進椎體間融合，並以骨釘固定穩定脊柱；符合條件的病人可採用微創通道與經皮骨釘固定以減少肌肉破壞。",
            "採檢完成後隨即開始廣效抗生素，再依培養與藥敏結果由骨科與感染科共同調整為精準用藥。實際傷口大小與手術時間依感染節段與是否需多節段重建而異。",
        ],
        "procedure_en": [
            "Preoperative MRI, CT, and laboratory studies define the extent of infection and spinal stability; localized early infections can often be managed through a single-stage posterior transforaminal approach.",
            "Infected disc material and necrotic bone are thoroughly debrided, with neural decompression performed when indicated.",
            "Deep intraoperative tissue specimens are collected for aerobic and anaerobic cultures, mycobacterial testing and PCR, fungal cultures, and histopathology.",
            "Autograft or allograft bone is placed for interbody fusion and the segment is stabilized with pedicle screws; suitable patients may undergo minimally invasive tubular debridement with percutaneous pedicle screw fixation.",
            "Broad-spectrum intravenous antibiotics are started immediately after specimen collection and tailored with Infectious Diseases specialists once culture results return. Incision length and operative time depend on the number of involved levels and whether multilevel reconstruction is required.",
        ],
        "stats_zh": [
            {"value": "33.4 天", "label": "早期手術組平均住院天數（單純抗生素組 51.2 天）"},
            {"value": "83.7%", "label": "術中深部組織培養陽性率（單純抗生素組 48.9%）"},
            {"value": "31.0 天", "label": "早期手術組平均抗生素療程（單純抗生素組 46.0 天）"},
            {"value": "8% vs 13%", "label": "統合分析死亡率比較（早期手術組 vs 保守治療組）"},
        ],
        "stats_en": [
            {"value": "33.4 days", "label": "Mean hospital stay with early surgery (vs. 51.2 days with antibiotics alone)"},
            {"value": "83.7%", "label": "Positive tissue culture rate (vs. 48.9% with antibiotics alone)"},
            {"value": "31.0 days", "label": "Mean antibiotic duration with early surgery (vs. 46.0 days alone)"},
            {"value": "8% vs. 13%", "label": "Mortality in 2023 meta-analysis (early surgery vs. conservative care)"},
        ],
        "advantages_zh": [
            "縮短住院與抗生素療程：林口長庚 2017 年針對 90 例原發性化膿性脊椎炎的回溯性世代研究顯示，早期手術併用抗生素組（43 例）平均住院 33.4 天、抗生素療程 31.0 天，均明顯短於單純抗生素組（47 例，分別為 51.2 天與 46.0 天）。",
            "提高致病菌檢出率：術中直接採取深部感染組織，培養陽性率達 83.7%（單純抗生素組 48.9%），有助於感染科選擇最合適的標靶抗生素。",
            "較佳的疼痛改善、生活功能與脊椎排列：術後 12 個月追蹤顯示，早期手術組背痛分數（VAS 0.8 vs 1.7）與功能障礙指數（ODI 8.8 vs 14.5）皆較低，且能維持或矯正後凸角度（平均矯正 −2.1°，相較單純抗生素組惡化 +1.2°）。",
            "較低的死亡率與治療失敗率：2023 年納入長庚研究在內的 21 篇系統性回顧與統合分析（共 10,954 例）顯示，早期手術組較保守治療組有較低死亡率（8% vs 13%）、較低再燃或治療失敗率（15% vs 21%），且平均縮短住院 7.75 天（主要基於觀察性研究，仍受病人選擇因素影響）。",
        ],
        "advantages_en": [
            "Shorter hospital stay and antibiotic course: In Linkou Chang Gung's 2017 retrospective cohort of 90 patients with primary pyogenic spondylodiscitis, early surgery plus antibiotics (n = 43) achieved shorter mean hospitalization (33.4 vs. 51.2 days) and shorter antibiotic duration (31.0 vs. 46.0 days) than antibiotics alone (n = 47).",
            "Higher pathogen identification rate: Direct deep-tissue sampling yielded an 83.7% positive culture rate (vs. 48.9% with antibiotics alone), enabling targeted antimicrobial therapy.",
            "Better pain relief, function, and alignment: At 12-month follow-up, early-surgery patients reported lower back pain (VAS 0.8 vs. 1.7) and disability (ODI 8.8 vs. 14.5) scores, with improved kyphosis correction (−2.1° vs. +1.2° progression).",
            "Lower mortality and treatment failure: A 2023 systematic review and meta-analysis of 21 studies (10,954 patients, including the 2017 Chang Gung cohort) found lower mortality (8% vs. 13%), lower relapse or treatment failure (15% vs. 21%), and a 7.75-day shorter hospital stay with early surgery (primarily observational studies; patient selection remains a factor).",
        ],
        "recovery_zh": [
            "住院與每週追蹤：術後每週抽血追蹤發炎指數，並由骨科與感染科共同追蹤調整用藥；本科臨床路徑的出院目安約為 4 週，實際住院天數依感染控制與全身狀況而定。",
            "完整抗生素療程：清創固定後一般須完成靜脈注射抗生素 4 至 6 週，再銜接口服抗生素約 6 週，總療程約 10 至 12 週。",
            "早期下床與背架保護：穩定的脊椎內固定有助於病人儘早下床行走；術後通常需配戴外固定背架保護約 3 個月，並依門診 X 光與臨床追蹤逐步恢復日常活動與工作。",
        ],
        "recovery_en": [
            "Hospitalization and weekly monitoring: Inflammatory markers are checked weekly in collaboration with Infectious Diseases specialists; typical discharge under our clinical pathway is around 4 weeks, depending on infection control and overall medical status.",
            "Structured antibiotic course: Postoperative therapy typically consists of 4 to 6 weeks of intravenous antibiotics followed by 6 weeks of oral antibiotics (10 to 12 weeks total).",
            "Early ambulation and bracing: Stable spinal fixation allows patients to stand and walk early. An external spinal brace is typically worn for about 3 months, with gradual return to daily activities and work guided by outpatient follow-up.",
        ],
        "risks_zh": [
            "感染持續、控制不佳或復發，可能需要調整抗生素療程或進行再次清創手術。",
            "一般脊椎手術相關風險，包括傷口癒合不良、術中出血、神經刺激或損傷、骨癒合延遲或內固定鬆動。",
            "高齡或合併多重慢性疾病、營養與全身狀況虛弱者，手術與麻醉風險較高，需由骨科與感染科跨團隊共同評估最適合的治療時機。",
        ],
        "risks_en": [
            "Persistent or recurrent infection, which may require antibiotic adjustment or repeat surgical debridement.",
            "General spine surgery risks, including wound healing problems, bleeding, nerve irritation or injury, delayed bone fusion, or implant loosening.",
            "Higher perioperative risk in elderly, frail, or medically complex patients, requiring joint evaluation by orthopedic and infectious disease teams.",
        ],
        "warning_zh": "術後或追蹤期間若出現持續發燒、背痛明顯加劇、傷口紅腫滲液，或下肢無力、麻木加重等情形，必要的時候可以先到門診或急診。",
        "warning_en": "If you develop persistent fever, worsening back pain, wound redness or drainage, or progressive leg weakness or numbness during recovery, visit the outpatient clinic or emergency department early if needed.",
        "images": [
            {
                "src": "images/featured/spinal-infection-mis-diagram.jpg",
                "caption_zh": "微創經椎間孔病灶清創、植骨與經皮骨釘固定手術示意圖，透過小型通道清除感染組織並穩定脊柱。",
                "caption_en": "Diagram of minimally invasive tubular transforaminal debridement, bone grafting, and percutaneous pedicle screw fixation.",
            },
            {
                "src": "images/featured/spinal-infection-tlidf-diagram.jpg",
                "caption_zh": "後方經椎間孔椎體間清創融合（TLIDF）示意圖：清除受感染之椎間盤與壞死骨組織後，植入骨材並以骨釘固定。",
                "caption_en": "Illustration of posterior transforaminal lumbar interbody debridement and fusion (TLIDF) with bone grafting and pedicle screw stabilization.",
            },
            {
                "src": "images/featured/spinal-infection-early-preop.jpg",
                "caption_zh": "早期轉介之腰椎感染病例術前核磁共振，病灶仍侷限且尚未演變為嚴重後凸變形。",
                "caption_en": "Preoperative lumbar MRI of an early-referred spinal infection case, showing localized involvement without severe kyphotic collapse.",
            },
            {
                "src": "images/featured/spinal-infection-early-postop.jpg",
                "caption_zh": "早期手術病例術後腰椎側面 X 光：僅以局部後方清創與椎體間固定即完成穩定，依術中培養精準用藥後數週出院。",
                "caption_en": "Postoperative lateral lumbar X-ray after early posterior debridement and interbody fusion; culture-guided antibiotics allowed discharge within weeks.",
            },
            {
                "src": "images/featured/spinal-infection-late-postop.jpg",
                "caption_zh": "對照病例（延遲手術）：長期保守治療 8 個月後進展為嚴重椎體破壞與後凸變形，需多節段固定至骨盆與前方重建，凸顯早期評估的重要性。",
                "caption_en": "Contrast case (delayed surgery): after 8 months of conservative treatment, severe bone loss and kyphosis required multilevel spinopelvic fixation and anterior reconstruction.",
            },
        ],
        "pmids": [
            "42314843",
            "31077901",
            "30223785",
            "28449655",
            "29049254",
            "25228109",
        ],
    }
]


def _load_publications_by_pmid() -> dict:
    path = ROOT / "data" / "publications.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, list):
        items = data
    else:
        items = []
        for v in data.values():
            if isinstance(v, list):
                items.extend(v)
    return {str(p.get("pmid", "")): p for p in items if isinstance(p, dict) and p.get("pmid")}


def _pub_link_html(paper: dict) -> str:
    links = []
    doi = (paper.get("doi") or "").strip()
    pmid = str(paper.get("pmid") or "").strip()
    if doi:
        links.append(f'<a href="https://doi.org/{e(doi)}" target="_blank" rel="noopener">DOI</a>')
    if pmid:
        links.append(f'<a href="https://pubmed.ncbi.nlm.nih.gov/{e(pmid)}/" target="_blank" rel="noopener">PubMed</a>')
    return " · ".join(links)


def _prefix(lang: str, slug: str) -> str:
    full = ("en/" if lang == "en" else "") + slug
    return "../" * full.count("/")


# Former /procedures/ sections. Content is extracted from the original generator
# so that approved text, images and captions remain verbatim.
LEGACY_PROCEDURES = [
    ("minimally-invasive-fusion", "images/features/mis-implant-model.jpg",
     "椎間融合器與骨釘模型。", "Model of an interbody cage and pedicle screws.",
     "依病情評估單純減壓、融合手術或人工椎間盤置換。",
     "Assessment for decompression, spinal fusion or artificial disc replacement."),
    ("thoracic-interbody-debridement", "images/features/endo-approach.jpg",
     "胸椎椎體間清創減壓路徑示意。", "Approach for thoracic interbody debridement and decompression.",
     "胸椎椎體間的清創與減壓。",
     "Interbody debridement and decompression of the thoracic spine."),
    ("endoscopic-spine-surgery", "images/features/endo-view.jpg",
     "內視鏡手術視野。", "Endoscopic view.",
     "經由小切口，以內視鏡進行神經減壓。",
     "Endoscopic nerve decompression through a small incision."),
    ("cervical-surgery", "images/featured/cervical-surgery-illustration.svg",
     "頸椎手術示意圖", "Illustration of cervical spine surgery",
     "以前路或後路減壓，並依病情考慮椎板成形術。",
     "Anterior or posterior decompression, with laminoplasty for suitable patients."),
    ("scoliosis-kyphosis-correction", "images/featured/scoliosis-kyphosis-correction-illustration.svg",
     "脊椎側彎示意圖", "Illustration of scoliosis",
     "依全脊椎排列，規劃矯正目標與固定範圍。",
     "Correction goals and fusion levels based on whole-spine alignment."),
    ("reconstruction", "images/features/tumour-reconstruction.jpg",
     "脊椎腫瘤切除、標本與重建影像。", "Spinal tumor excision, specimen and reconstruction.",
     "依神經受壓、骨質與脊椎穩定度規劃手術。",
     "Surgery planned around nerve compression, bone quality and spinal stability."),
    ("revision-surgery", "images/featured/revision-surgery-illustration.svg",
     "翻修手術示意圖", "Illustration of revision surgery",
     "檢視症狀、既往手術與影像，決定是否再次手術。",
     "Review of symptoms, earlier operations and imaging to assess further surgery."),
    ("nerve-blocks", "images/featured/nerve-blocks-illustration.svg",
     "神經阻斷術示意圖", "Illustration of a nerve block",
     "在影像導引下注射藥物，診斷與治療脊椎相關疼痛。",
     "Image-guided injections to diagnose and treat spine-related pain."),
]


def configure_legacy(source) -> None:
    global LEGACY_SOURCE
    LEGACY_SOURCE = source


LEGACY_SOURCE = None


def legacy_sections(lang: str) -> list:
    if LEGACY_SOURCE is None:
        return []
    html = LEGACY_SOURCE(lang)
    sections = re.findall(r'<section class="section"><h2>(.*?)</h2>(.*?)</section>', html, flags=re.S)
    if len(sections) != len(LEGACY_PROCEDURES):
        raise ValueError("Unexpected number of original procedure sections")
    return sections


def overview_items(lang: str) -> list:
    items = []
    zh = lang == "zh"
    old_prefix = "../" if zh else "../../"
    new_prefix = _prefix(lang, "featured/item/")
    details = {}
    for meta, (title, content) in zip(LEGACY_PROCEDURES, legacy_sections(lang)):
        slug, image, alt_zh, alt_en, sum_zh, sum_en = meta
        items.append({
            "slug": slug,
            "title": unescape(title),
            "summary": sum_zh if zh else sum_en,
            "image": image,
            "alt": alt_zh if zh else alt_en,
        })
        content = content.replace(f'"{old_prefix}images/', f'"{new_prefix}images/')
        details[slug] = (title, content)
        if slug == "thoracic-interbody-debridement":
            items.extend(featured_card(proc, lang) for proc in FEATURED_PROCEDURES)
    if LEGACY_SOURCE is None:
        items.extend(featured_card(proc, lang) for proc in FEATURED_PROCEDURES)
    return items, details


def featured_card(proc: dict, lang: str) -> dict:
    return {
        "slug": proc["slug"],
        "title": proc["title_" + lang],
        "summary": proc["summary_" + lang],
        "image": proc["card_image"],
        "alt": proc["card_alt_" + lang],
    }




def render_overview(lang: str) -> str:
    p = _prefix(lang, "featured/")
    if lang == "zh":
        eyebrow = "特色手術"
        h1 = "林口長庚脊椎科特色手術"
        lead = "本科會向病人及家人說明治療目的、風險與其他選擇，並共同決定治療方式。"
    else:
        eyebrow = "Featured Procedures"
        h1 = "Featured Spine Procedures"
        lead = "We explain the purpose and risks of treatment, as well as the alternatives, and decide on a course of treatment with patients and their families."

    cards = []
    items, _ = overview_items(lang)
    for proc in items:
        title = proc["title"]
        summary = proc["summary"]
        alt = proc["alt"]
        href = f'{proc["slug"]}/'
        cards.append(f"""      <a class="featured-card" href="{e(href)}">
        <div class="featured-card-media">
          <img src="{p}{e(proc['image'])}" alt="{e(alt)}">
        </div>
        <div class="featured-card-body">
          <h2>{e(title)}</h2>
          <p class="featured-card-summary">{e(summary)}</p>
        </div>
      </a>""")

    return f"""
  <section class="page-hero"><div class="wrap">
    <p class="eyebrow">{e(eyebrow)}</p>
    <h1>{e(h1)}</h1>
    <p>{e(lead)}</p>
  </div></section>
  <main id="content"><div class="wrap">
    <section class="section">
      <div class="featured-grid">
{chr(10).join(cards)}
      </div>
    </section>
  </div></main>
"""


def render_detail(proc: dict, lang: str) -> str:
    slug = f'featured/{proc["slug"]}/'
    p = _prefix(lang, slug)
    pubs_by_pmid = _load_publications_by_pmid()

    zh = lang == "zh"
    title = proc["title_zh"] if zh else proc["title_en"]
    summary = proc["summary_zh"] if zh else proc["summary_en"]
    eyebrow = "特色手術" if zh else "Featured Procedure"

    overview_paras = "".join(f"<p>{e(t)}</p>" for t in (proc["overview_zh"] if zh else proc["overview_en"]))
    indications_lis = "".join(f"<li>{e(t)}</li>" for t in (proc["indications_zh"] if zh else proc["indications_en"]))
    procedure_lis = "".join(f"<li>{e(t)}</li>" for t in (proc["procedure_zh"] if zh else proc["procedure_en"]))
    advantages_lis = "".join(f"<li>{e(t)}</li>" for t in (proc["advantages_zh"] if zh else proc["advantages_en"]))
    recovery_lis = "".join(f"<li>{e(t)}</li>" for t in (proc["recovery_zh"] if zh else proc["recovery_en"]))
    risks_lis = "".join(f"<li>{e(t)}</li>" for t in (proc["risks_zh"] if zh else proc["risks_en"]))
    warning_text = proc["warning_zh"] if zh else proc["warning_en"]

    stats_html = "".join(
        f'<div class="featured-stat"><strong>{e(s["value"])}</strong><span>{e(s["label"])}</span></div>'
        for s in (proc["stats_zh"] if zh else proc["stats_en"])
    )

    figs = []
    for img in proc["images"]:
        cap = img["caption_zh"] if zh else img["caption_en"]
        src = f'{p}{img["src"]}'
        figs.append(f"""        <figure class="featured-figure">
          <a href="{e(src)}" target="_blank" rel="noopener">
            <img src="{e(src)}" alt="{e(cap)}">
          </a>
          <figcaption>{e(cap)}</figcaption>
        </figure>""")

    pub_items = []
    for pmid in proc["pmids"]:
        paper = pubs_by_pmid.get(str(pmid))
        if not paper:
            continue
        year = paper.get("year", "")
        journal = paper.get("journal", "")
        p_title = paper.get("title", "")
        authors = paper.get("authors", "")
        links = _pub_link_html(paper)
        meta_parts = [x for x in [str(year) if year else "", journal] if x]
        meta = " · ".join(meta_parts)
        pub_items.append(f"""        <li class="featured-pub">
          <div class="featured-pub-title">{e(p_title)}</div>
          <div class="featured-pub-authors">{e(authors)}</div>
          <div class="featured-pub-meta">{e(meta)}{(" · " + links) if links else ""}</div>
        </li>""")

    h_overview = "手術簡介" if zh else "Overview"
    h_indications = "適合哪些病人" if zh else "Who May Benefit (Indications)"
    h_procedure = "手術怎麼做" if zh else "How the Surgery Is Performed"
    h_advantages = "優點" if zh else "Advantages"
    h_recovery = "術後恢復與住院" if zh else "Recovery and Hospital Stay"
    h_risks = "可能的風險" if zh else "Potential Risks and Limitations"
    h_images = "圖片" if zh else "Clinical Images and Diagrams"
    h_pubs = "相關論文" if zh else "Related Publications"
    img_hint = "點選圖片可另開視窗檢視完整解析度。" if zh else "Select any image to open it at full resolution."

    return f"""
  <section class="page-hero"><div class="wrap">
    <p class="eyebrow">{e(eyebrow)}</p>
    <h1>{e(title)}</h1>
    <p>{e(summary)}</p>
  </div></section>
  <main id="content"><div class="wrap">
    <section class="section">
      <h2>{e(h_overview)}</h2>
      <div class="featured-prose">
        {overview_paras}
      </div>
    </section>

    <section class="section">
      <h2>{e(h_indications)}</h2>
      <ul class="feature-points">
        {indications_lis}
      </ul>
    </section>

    <section class="section">
      <h2>{e(h_procedure)}</h2>
      <ol class="featured-steps">
        {procedure_lis}
      </ol>
    </section>

    <section class="section">
      <h2>{e(h_advantages)}</h2>
      <div class="featured-stats">
        {stats_html}
      </div>
      <ul class="feature-points">
        {advantages_lis}
      </ul>
    </section>

    <section class="section">
      <h2>{e(h_recovery)}</h2>
      <ul class="feature-points">
        {recovery_lis}
      </ul>
    </section>

    <section class="section">
      <h2>{e(h_risks)}</h2>
      <ul class="feature-points">
        {risks_lis}
      </ul>
      <div class="featured-warning">
        <p>{e(warning_text)}</p>
      </div>
    </section>

    <section class="section">
      <h2>{e(h_images)}</h2>
      <p class="featured-img-hint">{e(img_hint)}</p>
      <div class="featured-gallery">
{chr(10).join(figs)}
      </div>
    </section>

    <section class="section">
      <h2>{e(h_pubs)}</h2>
      <ol class="featured-pubs">
{chr(10).join(pub_items)}
      </ol>
    </section>
  </div></main>
"""


def pages(doctors: list) -> list:
    out = [
        (
            "featured/",
            "featured/",
            lambda lang: render_overview(lang),
            "特色手術｜林口長庚脊椎科",
            "Featured Procedures | Linkou Spine Division",
            "林口長庚脊椎科特色手術總覽。",
            "Overview of featured spine procedures at Linkou Chang Gung Memorial Hospital.",
        )
    ]
    for proc in FEATURED_PROCEDURES:
        out.append(
            (
                f'featured/{proc["slug"]}/',
                "featured/",
                lambda lang, _p=proc: render_detail(_p, lang),
                f'{proc["title_zh"]}｜特色手術｜林口長庚脊椎科',
                f'{proc["title_en"]} | Featured Procedures | Linkou Spine Division',
                proc["summary_zh"],
                proc["summary_en"],
            )
        )
    out[1:1] = legacy_pages()
    return out


def render_legacy_detail(index: int, lang: str) -> str:
    slug = LEGACY_PROCEDURES[index][0]
    _, details = overview_items(lang)
    title, content = details[slug]
    eyebrow = "特色手術" if lang == "zh" else "Featured Procedures"
    # The page heading carries the original section title.
    only_images = "<img " in content and "<li>" not in content and "<p>" not in content
    cls = "section featured-legacy featured-legacy-single" if only_images else "section featured-legacy"
    return f"""
  <section class="page-hero"><div class="wrap">
    <p class="eyebrow">{e(eyebrow)}</p>
    <h1>{title}</h1>
  </div></section>
  <main id="content"><div class="wrap">
    <section class="{cls}">{content}</section>
  </div></main>
"""


def legacy_pages() -> list:
    out = []
    zh_sections = legacy_sections("zh")
    en_sections = legacy_sections("en")
    for i, meta in enumerate(LEGACY_PROCEDURES if LEGACY_SOURCE is not None else []):
        out.append((
            f"featured/{meta[0]}/",
            "featured/",
            lambda lang, _i=i: render_legacy_detail(_i, lang),
            f"{unescape(zh_sections[i][0])}｜特色手術｜林口長庚脊椎科",
            f"{unescape(en_sections[i][0])} | Featured Procedures | Linkou Spine Division",
            meta[4],
            meta[5],
        ))
    return out


def write_redirects() -> None:
    for lang in ("zh", "en"):
        folder = "procedures/" if lang == "zh" else "en/procedures/"
        target = "/featured/" if lang == "zh" else "/en/featured/"
        label = "特色手術" if lang == "zh" else "Featured Procedures"
        html_lang = "zh-Hant" if lang == "zh" else "en"
        dest = ROOT / folder / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(f"""<!DOCTYPE html>
<html lang="{html_lang}">
<head>
  <meta charset="utf-8">
  <meta name="robots" content="noindex">
  <title>{label}</title>
  <link rel="canonical" href="https://linkouspine.com{target}">
  <meta http-equiv="refresh" content="0; url={target}">
  <script>location.replace("{target}");</script>
</head>
<body>
</body>
</html>
""", encoding="utf-8")
