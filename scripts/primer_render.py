#!/usr/bin/env python3
"""Render the Spine Primer pages (長庚脊椎入門圖解) for both languages."""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DATA = HERE / "primer"

FIG_FILE = {
    "2-01": "u2-01.jpg",
    "2-06": "u2-06.jpg",
    "2-08": "u2-08.jpg",
    "2-13": "u2-13.jpg",
    "2-14": "u2-14.jpg",
    "2-02": "u2-02.jpg",
    "2-03": "u2-03.jpg",
    "2-04": "u2-04.jpg",
    "2-07": "u2-07.jpg",
    "2-09": "u2-09.jpg",
    "2-10": "u2-10.jpg",
    "2-11": "u2-11.jpg",
    "2-12": "u2-12.jpg",
    "2-17": "u2-17.jpg",
    "3-flow1": "u3-flow1.png",
    "3-flow1-en": "u3-flow1-en.svg",
    "3-flow2": "u3-flow2.png",
    "3-flow2-en": "u3-flow2-en.svg",
    "4-01": "u4-01.png",
    "4-05": "u4-05.png",
    "4-07": "u4-07.png",
    "4-09": "u4-09.png",
    "4-12": "u4-12.png",
    "4-trauma": "u4-trauma.png",
    "4-tlics": "u4-tlics.png",
    "4-dxa": "u4-dxa.png",
    "4-prevention": "u4-prevention.png",
    "4-flow1": "u4-flow1.png",
    "4-flow1-en": "u4-flow1-en.svg",
    "6-flow1": "u6-flow1.png",
    "6-flow1-en": "u6-flow1-en.svg",
    "7-flow1": "u7-flow1.png",
    "7-flow1-en": "u7-flow1-en.svg",
    "5-01": "u5-01.jpg",
    "5-01-2": "u5-01-2.jpg",
    "5-02": "u5-02.jpg",
    "5-03": "u5-03.jpg",
    "5-04": "u5-04.jpg",
    "5-04-2": "u5-04-2.jpg",
    "5-05": "u5-05.jpg",
    "5-06": "u5-06.jpg",
    "5-07": "u5-07.jpg",
    "5-08": "u5-08.jpg",
    "5-09": "u5-09.jpg",
    "5-10": "u5-10.jpg",
    "5-11": "u5-11.jpg",
    "5-13": "u5-13.jpg",
    "5-13-2": "u5-13-2.jpg",
    "8-01": "u9-01.jpg",
    "8-02A": "u9-02A.jpg",
    "8-02B": "u9-02B.jpg",
    "8-03": "u9-03.jpg",
    "8-04": "u9-04.jpg",
    "8-05A": "u9-05A.jpg",
    "8-05B": "u9-05B.jpg",
    "8-06": "u9-06.jpg",
    "8-07": "u9-07.jpg",
    "8-08": "u9-08.jpg",
    "8-09": "u9-09.jpg",
    "8-10": "u9-10.jpg",
    "8-11": "u9-11.jpg",
    "8-12": "u9-12.jpg",
    "8-13": "u9-13.jpg",
}

UNITS = [
    {
        "id": "u1", "slug": "primer/anatomy/", "draft": True,
        "zh_no": "第一單元", "en_no": "Unit 1",
        "zh_title": "脊椎構造與基本評估", "en_title": "Spinal Anatomy and Basic Assessment",
        "zh_ch": "第 1–3 章", "en_ch": "Chapters 1–3",
        "zh_author": "陳韋誠 醫師", "en_author": "Wei-Cheng Chen, MD",
        "zh_desc": "脊椎（spine）與神經的基本構造、病史與神經學檢查（neurological examination）、X 光、CT、MRI 入門。",
        "en_desc": "Basic spinal and neural anatomy, history and neurological examination, and introduction to X-ray, CT, and MRI.",
    },
    {
        "id": "u2", "slug": "primer/cervical/",
        "zh_no": "第二單元", "en_no": "Unit 2",
        "zh_title": "常見頸椎疾病", "en_title": "Common Cervical Spine Disorders",
        "zh_ch": "第 4–6 章", "en_ch": "Chapters 4–6",
        "zh_author": "邱炳燁 醫師", "en_author": "Ping-Yeh Chiu, MD, PhD",
        "zh_desc": "頸部疼痛與退化、頸椎神經根病變（cervical radiculopathy）、頸椎脊髓病變（cervical myelopathy）。",
        "en_desc": "Neck pain and degeneration, cervical radiculopathy, and cervical myelopathy.",
    },
    {
        "id": "u3", "slug": "primer/thoracolumbar/", "draft": True,
        "zh_no": "第三單元", "en_no": "Unit 3",
        "zh_title": "常見胸腰椎疾病", "en_title": "Common Thoracic and Lumbar Spine Disorders",
        "zh_ch": "第 7–9 章", "en_ch": "Chapters 7–9",
        "zh_author": "陳韋誠 醫師", "en_author": "Wei-Cheng Chen, MD",
        "zh_desc": "下背痛（low back pain）的初步評估、腰椎椎間盤突出（lumbar disc herniation）、腰椎狹窄（lumbar spinal stenosis）與脊椎滑脫（spondylolisthesis）。",
        "en_desc": "Initial evaluation of low back pain, lumbar disc herniation, and lumbar spinal stenosis and spondylolisthesis.",
    },
    {
        "id": "u4", "slug": "primer/fractures/",
        "zh_no": "第四單元", "en_no": "Unit 4",
        "zh_title": "脊椎骨折與骨質疏鬆", "en_title": "Spinal Fractures and Osteoporosis",
        "zh_ch": "第 10–12 章", "en_ch": "Chapters 10–12",
        "zh_author": "蔡宗廷 醫師", "en_author": "Tsung-Ting Tsai, MD, PhD",
        "zh_desc": "脊椎外傷與骨折初步評估、骨質疏鬆（osteoporosis）與椎體壓迫性骨折（vertebral compression fracture）、脊椎骨折的治療與追蹤。",
        "en_desc": "Initial evaluation of spinal trauma and fractures, osteoporosis and vertebral compression fractures, and treatment and follow-up.",
    },
    {
        "id": "u5", "draft": True, "slug": "primer/spinal-infection/",
        "zh_no": "第五單元", "en_no": "Unit 5",
        "zh_title": "脊椎感染", "en_title": "Spinal Infection",
        "zh_ch": "第 13–15 章", "en_ch": "Chapters 13–15",
        "zh_author": "高福成 醫師", "en_author": "Fu-Cheng Kao, MD, PhD",
        "zh_desc": "何時懷疑脊椎感染（spinal infection）、抽血與影像與病原檢查、治療與追蹤。",
        "en_desc": "When to suspect spinal infection, blood tests, imaging and pathogen identification, treatment and follow-up.",
    },
    {
        "id": "u6", "slug": "primer/tumors/", "draft": True,
        "zh_no": "第六單元", "en_no": "Unit 6",
        "zh_title": "脊椎腫瘤", "en_title": "Spinal Tumors",
        "zh_ch": "第 16–18 章", "en_ch": "Chapters 16–18",
        "zh_author": "葉祐成 醫師", "en_author": "Yu-Cheng Yeh, MD",
        "zh_desc": "認識脊椎腫瘤（spinal tumor）與轉移（metastasis）、腫瘤的影像與診斷、腫瘤治療目標與轉介時機。",
        "en_desc": "Understanding spinal tumors and metastases, imaging and diagnosis, and treatment goals and referral timing.",
    },
    {
        "id": "u7", "slug": "primer/scoliosis/", "draft": True,
        "zh_no": "第七單元", "en_no": "Unit 7",
        "zh_title": "側彎、後凸與脊椎平衡", "en_title": "Scoliosis, Kyphosis, and Spinal Balance",
        "zh_ch": "第 19–21 章", "en_ch": "Chapters 19–21",
        "zh_author": "葉祐成 醫師", "en_author": "Yu-Cheng Yeh, MD",
        "zh_desc": "脊椎側彎（scoliosis）入門、脊椎後凸（kyphosis）與整體平衡、側彎評估與治療原則。",
        "en_desc": "Introduction to scoliosis, kyphosis and global spinal balance, and evaluation and treatment principles.",
    },
    {
        "id": "u9", "draft": True, "slug": "primer/minimally-invasive/",
        "zh_no": "第八單元", "en_no": "Unit 8",
        "zh_title": "脊椎微創手術與內視鏡", "en_title": "Minimally Invasive and Endoscopic Spine Surgery",
        "zh_ch": "第 22–25 章", "en_ch": "Chapters 22–25",
        "zh_author": "高福成 醫師", "en_author": "Fu-Cheng Kao, MD, PhD",
        "zh_desc": "微創手術（minimally invasive surgery）的原理與選擇、脊椎內視鏡（spinal endoscopy）入門、內視鏡脊椎融合（endoscopic lumbar interbody fusion）、安全與學習重點。",
        "en_desc": "Principles and selection of minimally invasive surgery, introduction to spinal endoscopy, endoscopic lumbar fusion, and safety and learning points.",
    },
]

# Landing-page entries only; these units have no published pages.
PENDING_UNITS = []


CITE = re.compile(r"\[(R\d+[a-z]?(?:\s*[,，、]\s*R\d+[a-z]?)*)\]")


def e(text: str) -> str:
    return html.escape(text, quote=True)


def fmt(text: str) -> str:
    out = e(text)
    out = CITE.sub(lambda m: f'<sup class="cite">[{m.group(1)}]</sup>', out)
    return out


def paras_html(paras, cls=""):
    return "".join(f"<p{cls}>{fmt(p)}</p>" for p in paras if p.strip())


def split_label(text):
    if "｜" in text:
        a, b = text.split("｜", 1)
        return a.strip(), b.strip()
    if " | " in text:
        a, b = text.split(" | ", 1)
        return a.strip(), b.strip()
    return "", text.strip()


def render_table(rows):
    head = rows[0]
    body = rows[1:]
    th = "".join(f"<th>{fmt(c)}</th>" for c in head)
    trs = []
    for r in body:
        tds = "".join(f"<td>{'<br>'.join(fmt(x) for x in c.split(chr(10)))}</td>" for c in r)
        trs.append(f"<tr>{tds}</tr>")
    return f'<div class="table-scroll"><table class="primer-table"><thead><tr>{th}</tr></thead><tbody>{"".join(trs)}</tbody></table></div>'


def render_box(paras, lang):
    title = paras[0].strip()
    rest = [p.strip() for p in paras[1:]]
    kind = "note"
    low = title.lower()
    if (title.startswith("RED FLAGS") or "警訊" in title or "急症" in title or "立即通知" in title
            or "立即升級" in title or "疑似馬尾" in title or "不能等" in title or "重新分流" in title
            or "red flag" in low or "notify the spine team" in low or "escalate evaluation" in low
            or "suspected cauda equina" in low or "never delay" in low or "changes that cannot wait" in low
            or "re-triage immediately" in low or "initiate emergency" in low):
        kind = "alert"
    elif (title.startswith(("本章記住", "本章帶走", "本章三件事", "本頁記住", "Key points", "Three takeaways"))
            or low.startswith("remember")):
        kind = "remember"
    items = []
    plain = []
    for p in rest:
        if re.match(r"^(\d+\.|▸|•|□)", p):
            items.append(re.sub(r"^(▸|•)\s*", "", p))
        else:
            plain.append(p)
    inner = paras_html(plain)
    if items:
        inner += "<ul>" + "".join(f"<li>{fmt(x)}</li>" for x in items) + "</ul>"
    return f'<aside class="primer-box {kind}"><p class="box-title">{fmt(title)}</p>{inner}</aside>'


def render_cols(cells):
    parts = []
    for c in cells:
        title = c[0].strip() if c else ""
        rest = [p.strip() for p in c[1:]]
        items = [re.sub(r"^(▸|•)\s*", "", p) for p in rest if re.match(r"^(\d+\.|▸|•)", p)]
        plain = [p for p in rest if not re.match(r"^(\d+\.|▸|•)", p)]
        inner = paras_html(plain)
        if items:
            numbered = all(re.match(r"^\d+\.", x) for x in items)
            tag = "ol" if numbered else "ul"
            inner += f"<{tag}>" + "".join(f"<li>{fmt(re.sub(r'^\d+\.\s*', '', x))}</li>" for x in items) + f"</{tag}>"
        parts.append(f'<div class="primer-col"><p class="box-title">{fmt(title)}</p>{inner}</div>')
    cls = "primer-cols three" if len(parts) == 3 else "primer-cols"
    return f'<div class="{cls}">{"".join(parts)}</div>'


def fig_html(fig, cap, prefix, kept_caption_only=False):
    if fig in FIG_FILE and not kept_caption_only:
        src = f"{prefix}images/primer/{FIG_FILE[fig]}"
        bilingual = fig in ("4-01", "4-05", "4-07", "4-09", "4-12", "4-trauma", "4-tlics", "4-dxa", "4-prevention")
        version = ""
        if bilingual:
            import hashlib
            version = "?v=" + hashlib.sha256((ROOT / "images/primer" / FIG_FILE[fig]).read_bytes()).hexdigest()[:8]
            src += version
        img = f'<img src="{src}" alt="{e(cap)}" loading="lazy">'
        if fig in ("4-01", "4-07", "4-09", "4-12"):
            mobile = f"{prefix}images/primer/u4-{fig[2:]}-mobile.png"
            if bilingual:
                mobile += "?v=" + hashlib.sha256((ROOT / "images/primer" / f"u4-{fig[2:]}-mobile.png").read_bytes()).hexdigest()[:8]
            img = f'<picture><source media="(max-width: 700px)" srcset="{mobile}">{img}</picture>'
        return f'<figure class="primer-fig">{img}<figcaption>{fmt(cap)}</figcaption></figure>'
    return f'<p class="primer-caption">{fmt(cap)}</p>'


def render_blocks(blocks, lang, prefix):
    out = []
    toc = []
    i = 0
    n = len(blocks)
    list_buf = []
    list_kind = None

    def flush():
        nonlocal list_buf, list_kind
        if list_buf:
            tag = "ol" if list_kind == "ol" else "ul"
            out.append(f'<{tag} class="primer-list">' + "".join(f"<li>{fmt(x)}</li>" for x in list_buf) + f"</{tag}>")
        list_buf = []
        list_kind = None

    chap_no = 0
    while i < n:
        b = blocks[i]
        k = b["k"]
        if k == "item" and b["text"].count("→") >= 2:
            flush()
            steps = [x.strip() for x in re.split(r"\s*→\s*(?=\d+\.)", b["text"].strip())]
            out.append('<ol class="primer-flow">' + "".join(f"<li>{fmt(re.sub(r'^\d+\.\s*', '', x))}</li>" for x in steps) + "</ol>")
            i += 1
            continue
        if k in ("bullet", "item"):
            text = b["text"].strip()
            numbered = bool(re.match(r"^\d+\.", text))
            kind = "ol" if numbered else "ul"
            if list_kind and list_kind != kind:
                flush()
            list_kind = kind
            list_buf.append(re.sub(r"^\d+\.\s*", "", text) if numbered else text)
            i += 1
            continue
        flush()
        if k == "chapter":
            chap_no += 1
            cid = f"ch{chap_no}"
            toc.append((cid, b["text"].strip()))
            out.append(f'<h2 class="primer-chapter" id="{cid}">{fmt(b["text"].strip())}</h2>')
        elif k == "section":
            text = b["text"].strip()
            if " — " in text:
                a, d = text.split(" — ", 1)
                out.append(f'<h3 class="primer-section">{fmt(a)}</h3><p class="primer-deck">{fmt(d)}</p>')
            else:
                out.append(f'<h3 class="primer-section">{fmt(text)}</h3>')
        elif k == "crumb":
            # next paragraph is the subsection title, the one after may be a deck
            title = blocks[i+1]["text"].strip() if i+1 < n and blocks[i+1]["k"] == "p" else ""
            deck = ""
            used = 1
            if i+2 < n and blocks[i+2]["k"] == "p":
                deck = blocks[i+2]["text"].strip()
                used = 2
            out.append(f'<p class="primer-crumb">{fmt(b["text"].strip())}</p><h3 class="primer-section">{fmt(title)}</h3>')
            if deck:
                out.append(f'<p class="primer-deck">{fmt(deck)}</p>')
            i += used
        elif k == "goal":
            label, rest = split_label(b["text"])
            out.append(f'<p class="primer-goal">{fmt(b["text"].strip())}</p>')
        elif k == "point":
            label, rest = split_label(b["text"])
            sep = "｜" if "｜" in b["text"] else " | "
            if label:
                out.append(f'<p class="primer-point"><strong>{fmt(label)}</strong>{sep}{fmt(rest)}</p>')
            else:
                out.append(f'<p class="primer-point">{fmt(rest)}</p>')
        elif k == "callout" and b["text"].strip().startswith(("第二單元 ·", "Unit 2 ·")):
            text = b["text"].strip()
            out.append(f'<h2 class="primer-chapter" id="references">{fmt(text)}</h2>')
            toc.append(("references", text))
        elif k == "callout":
            text = b["text"].strip()
            m = re.match(r"^【(.+?)】(.*)$", text) or re.match(r"^\[(.+?)\](.*)$", text)
            if m:
                title, rest = m.group(1), m.group(2).strip()
            else:
                title, rest = text, ""
            low = title.lower()
            kind = "remember" if ("必記" in title or "key points" in low or "remember" in low) else "note"
            if "紅旗" in title or "警訊" in title or "red flag" in low or "warning" in low:
                kind = "alert"
            body = f"<p>{fmt(rest)}</p>" if rest else ""
            # following paragraph belongs to the callout if it is plain text and the callout had no inline body
            if not rest and i+1 < n and blocks[i+1]["k"] == "p":
                body = f'<p>{fmt(blocks[i+1]["text"].strip())}</p>'
                i += 1
            out.append(f'<aside class="primer-box {kind}"><p class="box-title">{fmt(title)}</p>{body}</aside>')
        elif k == "flow" or (k == "p" and "→" in b.get("text", "") and b["text"].strip().startswith("1.")):
            steps = [s.strip() for s in re.split(r"\s*→\s*", b["text"].strip())]
            out.append('<ol class="primer-flow">' + "".join(f"<li>{fmt(re.sub(r'^\d+\.\s*', '', s))}</li>" for s in steps) + "</ol>")
        elif k == "fig":
            out.append(fig_html(b["fig"], b["cap"], prefix, kept_caption_only=not b["keep"]))
        elif k == "figgroup":
            figs = b["figs"]
            caps = b["caps"]
            kept = [f for f in figs if f["keep"]]
            if 0 < len(kept) < len(figs) and len(caps) == len(figs) and figs[0]["fig"].startswith("5-"):
                cells = [
                    fig_html(f["fig"], caps[j], prefix, kept_caption_only=not f["keep"])
                    for j, f in enumerate(figs)
                ]
                out.append(f'<div class="primer-figs two">{"".join(cells)}</div>')
            elif kept and len(kept) == len(figs):
                cells = []
                for j, f in enumerate(figs):
                    cap = caps[j] if len(caps) == len(figs) else (caps[0] if caps else "")
                    cells.append(fig_html(f["fig"], cap, prefix))
                cls = "primer-figs two" if len(cells) > 1 else "primer-figs"
                # shared caption when one caption covers the group
                if len(caps) == 1 and len(figs) > 1:
                    cells = []
                    for f in figs:
                        src = f"{prefix}images/primer/{FIG_FILE[f['fig']]}"
                        cells.append(f'<figure class="primer-fig"><img src="{src}" alt="{e(caps[0])}" loading="lazy"></figure>')
                    out.append(f'<div class="{cls}">{"".join(cells)}</div><p class="primer-caption">{fmt(caps[0])}</p>')
                else:
                    out.append(f'<div class="{cls}">{"".join(cells)}</div>')
            else:
                for cap in caps:
                    out.append(f'<p class="primer-caption">{fmt(cap)}</p>')
        elif k == "table":
            out.append(render_table(b["rows"]))
        elif k == "box":
            out.append(render_box(b["paras"], lang))
        elif k == "cols":
            if b["cells"] and b["cells"][0] and b["cells"][0][0].startswith("[R"):
                left = b["cells"][0][0].strip()
                right = b["cells"][1]
                out.append(f'<p class="primer-ref"><strong>{fmt(left)}</strong> ' + "<br>".join(fmt(x) for x in right) + "</p>")
            else:
                out.append(render_cols(b["cells"]))
        elif k == "tabcap":
            out.append(f'<p class="primer-tabcap">{fmt(b["text"].strip())}</p>')
        elif k == "refhead":
            t = b["text"].strip()
            if t.startswith(("參考文獻", "資料來源", "參考來源", "References")):
                out.append(f'<h2 class="primer-chapter" id="references">{fmt(t)}</h2>')
                toc.append(("references", t))
            else:
                out.append(f'<p class="primer-crumb">{fmt(t)}</p>')
        elif k == "ref":
            out.append(f'<p class="primer-ref">{fmt(b["text"].strip())}</p>')
        elif k == "p":
            t = b["text"].strip()
            if t.startswith("第二單元 ·") or t.startswith("Unit 2 ·"):
                out.append(f'<h2 class="primer-chapter" id="references">{fmt(t)}</h2>')
                toc.append(("references", t))
            else:
                out.append(f"<p>{fmt(t)}</p>")
        else:
            raise ValueError(k)
        i += 1
    flush()
    return "\n".join(out), toc


def load(unit, lang):
    return json.loads((DATA / f"{unit}.{lang}.json").read_text(encoding="utf-8"))


def unit_body(unit, lang, prefix):
    blocks = load(unit["id"], lang)
    content, toc = render_blocks(blocks, lang, prefix)
    if lang == "zh":
        eyebrow = f'長庚脊椎入門圖解　{unit["zh_no"]}'
        h1 = unit["zh_title"]
        meta = f'主責醫師：{unit["zh_author"]}　｜　{unit["zh_ch"]}　｜　醫學生與住院醫師入門教材'
        back = "回脊椎入門圖解"
        toc_label = "本頁章節"
    else:
        eyebrow = f'Chang Gung Spine Primer · {unit["en_no"]}'
        h1 = unit["en_title"]
        meta = f'Lead author: {unit["en_author"]}　|　{unit["en_ch"]}　|　Teaching material for medical students and residents'
        back = "Back to the Spine Primer"
        toc_label = "On this page"
    toc_html = "".join(f'<li><a href="#{cid}">{e(t)}</a></li>' for cid, t in toc)
    index = f"{prefix}primer/" if lang == "zh" else f"{prefix}en/primer/"
    draft_badge = ""
    draft_note = ""
    if unit.get("draft"):
        if lang == "zh":
            draft_badge = ' <span class="primer-badge">編寫中</span>'
            draft_note = '\n    <aside class="primer-box alert primer-draft-note"><p class="box-title">編寫中</p><p>本單元為初稿，內容仍在審閱中，主責醫師可隨時修改。</p></aside>'
        else:
            draft_badge = ' <span class="primer-badge">In preparation</span>'
            draft_note = '\n    <aside class="primer-box alert primer-draft-note"><p class="box-title">In preparation</p><p>This unit is a draft under review; the lead author may revise it at any time.</p></aside>'
    return f"""
  <section class="page-hero"><div class="wrap">
    <p class="eyebrow">{e(eyebrow)}{draft_badge}</p>
    <h1>{e(h1)}</h1>
    <p>{e(meta)}</p>
  </div></section>
  <main id="content"><div class="wrap primer">{draft_note}
    <nav class="primer-toc" aria-label="{e(toc_label)}"><p>{e(toc_label)}</p><ol>{toc_html}</ol></nav>
    <article class="primer-body">
{content}
    </article>
    <p class="primer-back"><a href="{index}">{e(back)}</a></p>
  </div></main>
"""


def index_body(lang, prefix=""):
    cards = []
    for u in sorted(UNITS + PENDING_UNITS, key=lambda unit: int(unit["id"][1:])):
        if "slug" not in u:
            author = ""
            if u.get(f"{lang}_author"):
                label = "主責醫師：" if lang == "zh" else "Lead author: "
                author = f'<p class="primer-author">{label}{e(u[f"{lang}_author"])}</p>'
            sep = "　" if lang == "zh" else " · "
            status = "編寫中" if lang == "zh" else "In preparation"
            cards.append(f'<article class="feature primer-card primer-pending"><p class="eyebrow">{e(u[f"{lang}_no"])}{sep}{e(u[f"{lang}_ch"])}</p><h3>{e(u[f"{lang}_title"])}</h3>{author}<p class="primer-status"><span>{status}</span></p></article>')
            continue
        href = u["slug"].split("/")[-2] + "/"
        badge = ""
        if u.get("draft"):
            status = "編寫中" if lang == "zh" else "In preparation"
            badge = f'<p class="primer-status"><span>{status}</span></p>'
        if lang == "zh":
            cards.append(f'<a class="feature primer-card feature-link" href="{href}"><p class="eyebrow">{e(u["zh_no"])}　{e(u["zh_ch"])}</p><h3>{e(u["zh_title"])}</h3><p>{e(u["zh_desc"])}</p><p class="primer-author">主責醫師：{e(u["zh_author"])}</p>{badge}</a>')
        else:
            cards.append(f'<a class="feature primer-card feature-link" href="{href}"><p class="eyebrow">{e(u["en_no"])} · {e(u["en_ch"])}</p><h3>{e(u["en_title"])}</h3><p>{e(u["en_desc"])}</p><p class="primer-author">Lead author: {e(u["en_author"])}</p>{badge}</a>')
    if lang == "zh":
        return f"""
  <section class="page-hero"><div class="wrap"><p class="eyebrow">教學</p><h1>長庚脊椎入門圖解</h1><p class="hero-audience">醫學生與住院醫師專書</p><p>林口長庚骨科部脊椎科編寫，以圖解與基本概念為主的脊椎入門教材。</p></div></section>
  <main id="content"><div class="wrap">
    <section class="section">
      <p class="lede">《長庚脊椎入門圖解》依單元編排，各單元由主責醫師編寫。</p>
      <div class="feature-grid primer-index">{''.join(cards)}</div>
    </section>
  </div></main>
"""
    return f"""
  <section class="page-hero"><div class="wrap"><p class="eyebrow">Education</p><h1>Chang Gung Spine Primer</h1><p class="hero-audience">A textbook for medical students and residents</p><p>Written by the Spine Division, Department of Orthopaedic Surgery, Linkou Chang Gung Memorial Hospital, focusing on illustrations and basic concepts.</p></div></section>
  <main id="content"><div class="wrap">
    <section class="section">
      <p class="lede">The Chang Gung Spine Primer is arranged in units, each written by its lead author.</p>
      <div class="feature-grid primer-index">{''.join(cards)}</div>
    </section>
  </div></main>
"""


def pages():
    result = []
    result.append(("primer/", "primer/", index_body,
                   "長庚脊椎入門圖解｜林口長庚脊椎科",
                   "Chang Gung Spine Primer | Linkou Spine Division",
                   "林口長庚骨科部脊椎科為醫學生與住院醫師編寫的入門教材。",
                   "Introductory spine teaching material for medical students and residents, from the Linkou Spine Division."))
    for u in UNITS:
        def builder(lang, unit=u):
            prefix = "../../" if lang == "zh" else "../../../"
            return unit_body(unit, lang, prefix)
        result.append((u["slug"], "primer/", builder,
                       f'{u["zh_title"]}｜長庚脊椎入門圖解',
                       f'{u["en_title"]} | Chang Gung Spine Primer',
                       f'{u["zh_no"]}：{u["zh_title"]}。主責醫師：{u["zh_author"]}。',
                       f'{u["en_no"]}: {u["en_title"]}. Lead author: {u["en_author"]}.'))
    return result


def write_redirects() -> None:
    """Redirect retired /en/primer/ and /en/primer/<unit>/ URLs to Chinese pages."""
    targets = [("en/primer/", "/primer/", "長庚脊椎入門圖解｜林口長庚脊椎科")]
    for u in UNITS:
        targets.append((f'en/{u["slug"]}', f'/{u["slug"]}', f'{u["zh_title"]}｜長庚脊椎入門圖解'))
    for folder, target, label in targets:
        dest = ROOT / folder / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="utf-8">
  <meta name="robots" content="noindex">
  <title>{e(label)}</title>
  <link rel="canonical" href="https://linkouspine.com{target}">
  <meta http-equiv="refresh" content="0; url={target}">
  <script>location.replace("{target}");</script>
</head>
<body>
  <p><a href="{target}">{e(label)}</a></p>
</body>
</html>
""", encoding="utf-8")
