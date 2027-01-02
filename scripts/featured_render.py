#!/usr/bin/env python3
"""Render Featured Procedures overview and detail pages for linkouspine.com."""

from html import escape as e, unescape
import json
import re
from pathlib import Path

import featured_kao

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
            "凡是及早診斷出脊椎感染的病人，都可以及早接受手術治療。",
            "出現神經壓迫或神經功能障礙（如下肢無力、麻木或步態不穩）。",
            "椎體骨質破壞伴隨脊椎不穩定，或已出現矢狀面後凸（駝背）變形。",
            "影像顯示較大硬膜外膿瘍或明顯椎間盤炎。",
            "難治性劇烈背痛，或經抗生素等保守治療無效（例如治療後發炎指數 CRP 與紅血球沉降速率未見下降）。",
        ],
        "indications_en": [
            "Any patient diagnosed with spinal infection at an early stage can receive early surgical treatment.",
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
    ("thoracic-interbody-debridement", "images/features/thoracic-card.jpg",
     "胸椎椎體間清創減壓路徑示意。", "Approach for thoracic interbody debridement and decompression.",
     "以單一次後方手術清除胸椎感染病灶，並重建與固定脊柱。",
     "A single posterior operation to clear thoracic spinal infection, rebuild and stabilize the spine."),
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
]


# Physician-confirmed submissions merged into existing legacy pages
# (same procedure -> one page). Text is verbatim from the confirmed Word files;
# English is a faithful translation. No performing physician is named.
MERGED_PROCEDURES = {
    "cervical-surgery": {
        "source": "邱炳燁_特色手術1_醫師已確認.docx (2027-01-02)",
        "title_zh": "頸椎減壓椎板開窗成形術",
        "title_en": "Cervical Decompressive Laminoplasty",
        "summary_zh": "用於多節段頸椎脊髓病變，以保留頸椎活動度的後路減壓方式處理。",
        "summary_en": "For multilevel cervical myelopathy, treated with posterior decompression that preserves neck motion.",
        "card_image": "images/featured/cervical-laminoplasty-case.jpg",
        "card_alt_zh": "椎板成形術病例：術前矢狀 T2 磁振造影、術後側位 X 光與術後軸位電腦斷層",
        "card_alt_en": "Laminoplasty case: preoperative sagittal T2 MRI, postoperative lateral X-ray and postoperative axial CT",
        "indications_zh": [
            "多節段頸椎脊髓病變，出現手部動作變笨拙、走路不穩、手腳麻木等症狀，經醫師評估需要後路減壓者。",
            "頸椎仍維持前凸排列，適合從後方擴大椎管者。",
            "沒有明顯的節段不穩定或嚴重頸部疼痛者。",
            "頸椎後縱韌帶鈣化與脊髓病變（OPLL with myelopathy）。",
        ],
        "indications_en": [
            "Multilevel cervical myelopathy with symptoms such as clumsy hand movements, unsteady walking, or numbness in the hands and feet, when posterior decompression is recommended after evaluation.",
            "The cervical spine still maintains its lordosis, so the spinal canal can be enlarged from the back.",
            "No obvious segmental instability or severe neck pain.",
            "Ossification of the posterior longitudinal ligament with myelopathy (OPLL with myelopathy).",
        ],
        "procedure_intro_zh": "",
        "procedure_intro_en": "",
        "procedure_zh": [
            "頸椎減壓椎板開窗成形術是從頸部後方進行的減壓手術，主要用於多節段頸椎脊髓病變。",
            "手術時將椎板一側切開作為「開門側」，另一側保留作為「鉸鏈側」，再把椎板像開門一樣撐開，擴大椎管空間，讓受到壓迫的脊髓獲得減壓。",
            "開門側會以迷你骨板固定，維持撐開後的椎管空間。",
            "這項手術不需要融合，目標是解除脊髓壓迫。",
            "後方傷口長度約 10 公分；手術時間平均約 70 分鐘，實際情況依減壓節段數與個人病情而定。",
        ],
        "procedure_en": [
            "Cervical decompressive laminoplasty is a decompression operation performed from the back of the neck, mainly for multilevel cervical myelopathy.",
            "One side of the lamina is cut to form the \u201copen side,\u201d while the other side is kept as the \u201chinge side.\u201d The lamina is then opened like a door to enlarge the spinal canal and relieve pressure on the compressed spinal cord.",
            "The open side is fixed with miniplates to keep the enlarged spinal canal open.",
            "No fusion is needed; the goal is to relieve compression of the spinal cord.",
            "The incision at the back of the neck is about 10 cm long. The operation takes about 70 minutes on average, depending on the number of levels decompressed and each patient's condition.",
        ],
        "advantages_zh": [
            "從後方擴大椎管，可同時處理多節段的脊髓壓迫。",
            "不需融合，可保留頸椎活動度。",
            "不需處理椎體前方的構造，避免前路手術相關的吞嚥不適等問題。",
        ],
        "advantages_en": [
            "Enlarging the spinal canal from the back treats spinal cord compression at several levels at the same time.",
            "No fusion is needed, so neck motion is preserved.",
            "The structures in front of the vertebral bodies are not approached, avoiding problems of anterior surgery such as swallowing discomfort.",
        ],
        "recovery_zh": [
            "住院天數：約 4–7 天。",
            "下床時間：術後 24 小時內即可下床，並可同步進行肌力訓練。",
            "頸圈：使用軟式頸圈約 2 週。",
            "回到工作：約 4–6 週後可逐步回到工作，實際時間依工作性質與恢復狀況而定。",
            "術後會安排門診追蹤，並依恢復情況進行頸部活動與復健指導。",
        ],
        "recovery_en": [
            "Hospital stay: about 4–7 days.",
            "Getting out of bed: within 24 hours after surgery, together with strength training.",
            "Collar: a soft cervical collar for about 2 weeks.",
            "Return to work: gradually after about 4–6 weeks, depending on the type of work and recovery.",
            "Clinic follow-up is arranged after surgery, with guidance on neck movement and rehabilitation according to recovery.",
        ],
        "risks_zh": [
            "一般脊椎手術相關風險，包括傷口癒合不良、出血、感染、神經刺激或損傷。",
            "術後可能出現頸部後方痠痛或頸部活動度減少；少數病人可能出現肩膀抬舉無力（C5 神經麻痺），多數會隨時間逐漸改善。",
        ],
        "risks_en": [
            "General risks of spine surgery, including poor wound healing, bleeding, infection, and nerve irritation or injury.",
            "Aching at the back of the neck or reduced neck motion may occur after surgery. A few patients may have weakness lifting the shoulder (C5 nerve palsy), which usually improves over time.",
        ],
        "warning_zh": "若術後出現發燒、傷口紅腫滲液、手腳無力或麻木加重，請儘早回門診或至急診評估。",
        "warning_en": "If fever, wound redness, swelling or discharge, or increasing weakness or numbness in the arms or legs occurs after surgery, please return to the clinic or go to the emergency department as soon as possible.",
        "images": [
            {
                "src": "images/featured/cervical-laminoplasty-case.jpg",
                "caption_zh": "椎板成形術病例：術前矢狀 T2 磁振造影、術後側位 X 光與術後軸位電腦斷層。",
                "caption_en": "Laminoplasty case: preoperative sagittal T2 MRI, postoperative lateral X-ray and postoperative axial CT.",
            },
        ],
        "pmids": ["39894267"],
    },
    "minimally-invasive-fusion": {
        "source": "邱炳燁_特色手術2_醫師已確認.docx (2027-01-02)",
        "title_zh": "微創脊椎手術",
        "title_en": "Minimally Invasive Spine Surgery",
        "summary_zh": "以較小傷口處理退化性腰椎疾病，並應用於部分脊椎感染的治療。",
        "summary_en": "Smaller incisions for degenerative lumbar disease, also used to treat selected spinal infections.",
        "card_image": "images/featured/mis-tlif-postop.jpg",
        "card_alt_zh": "L4–5 微創經椎間孔腰椎融合術（MIS-TLIF）術後腰椎正面及側面 X 光",
        "card_alt_en": "Postoperative anteroposterior and lateral lumbar X-rays after L4–5 MIS-TLIF",
        "indications_zh": [
            "退化性腰椎疾病，例如腰椎椎間盤突出、腰椎管狹窄或腰椎滑脫，經藥物、復健等保守治療一段時間後症狀仍明顯者。",
            "出現下肢放射痛、麻木、無力，或因神經壓迫而行走距離受限者。",
            "部分脊椎感染，經評估適合以微創方式處理者。",
        ],
        "indications_en": [
            "Degenerative lumbar conditions, such as lumbar disc herniation, lumbar spinal stenosis or lumbar spondylolisthesis, with symptoms that remain significant after a period of conservative treatment such as medication and rehabilitation.",
            "Radiating leg pain, numbness or weakness, or walking distance limited by nerve compression.",
            "Selected spinal infections assessed as suitable for minimally invasive treatment.",
        ],
        "procedure_intro_zh": "",
        "procedure_intro_en": "",
        "procedure_zh": [
            "微創脊椎手術以較小的傷口處理退化性腰椎疾病，重點是最小化肌肉與韌帶組織的破壞。",
            "手術時經由小切口置入管狀撐開器，在顯微鏡或放大設備輔助下，清除壓迫神經的椎間盤或骨刺；若需要融合，可經由相同路徑植入椎體間支架並以骨釘固定。",
            "傷口大小：每個小切口約 2.5–4 公分；手術時間約 1.5–2 小時，實際情況依手術節段數與術式而定。",
        ],
        "procedure_en": [
            "Minimally invasive spine surgery treats degenerative lumbar disease through smaller incisions, with the focus on minimizing damage to muscles and ligaments.",
            "A tubular retractor is placed through a small incision, and the disc or bone spurs compressing the nerves are removed with the help of a microscope or magnification. If fusion is needed, an interbody cage can be inserted through the same route and secured with pedicle screws.",
            "Incision size: about 2.5–4 cm for each small incision. The operation takes about 1.5–2 hours, depending on the number of levels and the technique.",
        ],
        "advantages_zh": [
            "傷口較小。",
            "對背部肌肉的剝離較少，有助於術後恢復。",
            "可依病情選擇單純減壓或融合固定。",
            "軟組織破壞小，可減少未來鄰近節病變（adjacent segment disease）之機會。",
        ],
        "advantages_en": [
            "Smaller incisions.",
            "Less stripping of the back muscles, which helps recovery after surgery.",
            "Decompression alone or fusion with fixation can be chosen according to the condition.",
            "Less soft-tissue damage can reduce the chance of future adjacent segment disease.",
        ],
        "recovery_zh": [
            "術後 24 小時內即可移除所有管路、下床活動並進行肌力訓練；術後 1–2 天即可出院。",
        ],
        "recovery_en": [
            "Within 24 hours after surgery, all tubes and drains can be removed and patients can get out of bed and begin strength training. Patients can go home 1–2 days after surgery.",
        ],
        "risks_zh": [
            "一般脊椎手術相關風險，包括傷口癒合不良、出血、感染、神經刺激或損傷。",
            "若有進行融合，可能發生骨融合不完全或內固定鬆動；症狀也可能因鄰近節段退化而再次出現。",
        ],
        "risks_en": [
            "General risks of spine surgery, including poor wound healing, bleeding, infection, and nerve irritation or injury.",
            "If fusion is performed, incomplete bone fusion or loosening of the implants may occur. Symptoms may also return because of degeneration at adjacent levels.",
        ],
        "warning_zh": "若術後出現發燒、傷口紅腫滲液、下肢無力或麻木加重、大小便功能異常，請儘早回門診或至急診評估。",
        "warning_en": "If fever, wound redness, swelling or discharge, increasing leg weakness or numbness, or bladder or bowel problems occur after surgery, please return to the clinic or go to the emergency department as soon as possible.",
        "images": [
            {
                "src": "images/featured/mis-tlif-preop.jpg",
                "caption_zh": "L4–5 退化性腰椎滑脫接受微創經椎間孔腰椎融合術（MIS-TLIF），術前腰椎正面及側面 X 光。",
                "caption_en": "L4–5 degenerative spondylolisthesis treated with minimally invasive transforaminal lumbar interbody fusion (MIS-TLIF): preoperative anteroposterior and lateral lumbar X-rays.",
            },
            {
                "src": "images/featured/mis-tlif-postop.jpg",
                "caption_zh": "L4–5 退化性腰椎滑脫接受微創經椎間孔腰椎融合術（MIS-TLIF），術後腰椎正面及側面 X 光對照，展示滑脫復位、椎間高度重建與微創骨釘及融合器穩定固定。",
                "caption_en": "L4–5 degenerative spondylolisthesis treated with MIS-TLIF: postoperative anteroposterior and lateral lumbar X-rays showing reduction of the slip, restored disc height, and stable fixation with minimally invasive screws and an interbody cage.",
            },
        ],
        "pmids": ["40730877"],
    },
    "scoliosis-kyphosis-correction": {
        "source": "邱炳燁_特色手術3_醫師已確認.docx (2027-01-02)",
        "title_zh": "成人脊椎畸形矯正",
        "title_en": "Adult Spinal Deformity Correction",
        "summary_zh": "針對退化性側彎、駝背與矢狀面失衡，進行矯正手術。",
        "summary_en": "Corrective surgery for degenerative scoliosis, kyphosis and sagittal imbalance.",
        "card_image": "images/featured/asd-stage2-postop.jpg",
        "card_alt_zh": "成人脊椎畸形第二階段後位矯正術後全脊椎前後位與側位 X 光",
        "card_alt_en": "Anteroposterior and lateral whole-spine X-rays after second-stage posterior correction for adult spinal deformity",
        "indications_zh": [
            "成人退化性脊椎側彎，伴隨明顯下背痛或下肢神經壓迫症狀，經保守治療效果不佳者。",
            "駝背變形，導致站立或行走時身體前傾、容易疲勞者。",
            "矢狀面失衡，需要長時間出力才能維持直立姿勢，影響日常生活者。",
            "是否手術會依畸形程度、症狀、神經壓迫情形、骨質與全身健康狀況，由醫師與病人共同討論決定。",
        ],
        "indications_en": [
            "Adult degenerative scoliosis with significant low back pain or leg nerve-compression symptoms that respond poorly to conservative treatment.",
            "Kyphotic deformity that makes the body lean forward when standing or walking and causes easy fatigue.",
            "Sagittal imbalance that requires constant effort to stay upright and affects daily life.",
            "Whether to operate is decided together by the physician and the patient, based on the severity of the deformity, symptoms, nerve compression, bone quality and general health.",
        ],
        "procedure_intro_zh": "依畸形嚴重程度與脊椎柔軟度，手術主要分為以下兩種方式：",
        "procedure_intro_en": "Depending on the severity of the deformity and the flexibility of the spine, surgery mainly takes one of two forms:",
        "procedure_zh": [
            "階段性前位加後位手術：第一階段採側位斜前腰椎融合手術（OLIF），前側傷口約 4 公分，手術時間約 1 小時，術後當日即可下床活動；第二階段進行後位矯正與固定（視情況搭配截骨矯正），後方正中傷口依矯正範圍約 20–40 公分，手術時間約 2.5 小時，術後 24 小時內即可下床活動。",
            "單一階段後位手術：全程由後方進行減壓、固定與矯正（視情況搭配截骨矯正），後方正中傷口依矯正範圍約 20–40 公分，手術時間約 3 小時，術後約 24–36 小時可下床活動。",
        ],
        "procedure_en": [
            "Staged anterior and posterior surgery: the first stage is oblique lateral lumbar interbody fusion (OLIF) through an incision of about 4 cm on the front side, taking about 1 hour, and patients can get out of bed on the day of surgery. The second stage is posterior correction and fixation (with corrective osteotomy when needed) through a midline incision on the back of about 20–40 cm, depending on the extent of correction, taking about 2.5 hours; patients can get out of bed within 24 hours after surgery.",
            "Single-stage posterior surgery: decompression, fixation and correction are all performed from the back (with corrective osteotomy when needed) through a midline incision on the back of about 20–40 cm, depending on the extent of correction, taking about 3 hours; patients can get out of bed about 24–36 hours after surgery.",
        ],
        "advantages_zh": [
            "改善脊椎側彎與駝背排列，讓身體重心回到較平衡的位置。",
            "可同時處理合併的神經壓迫，改善下肢疼痛或無力。",
            "改善站立與行走姿勢，減輕因長期出力維持姿勢造成的疲勞與疼痛。",
        ],
        "advantages_en": [
            "Improves the alignment of scoliosis and kyphosis, bringing the body's center of gravity back to a more balanced position.",
            "Associated nerve compression can be treated at the same time, improving leg pain or weakness.",
            "Improves standing and walking posture, reducing the fatigue and pain caused by constant effort to hold the posture.",
        ],
        "recovery_zh": [
            "住院天數：約 7–10 天（視手術種類而定）。",
            "下床時間：階段性手術的第一階段前位 OLIF 術後當日即可下床活動；第二階段後位手術術後 24 小時內即可下床活動；單一階段後位手術術後 24–36 小時可下床活動。",
            "背架：術後可依醫師評估配戴背架約 3 個月。",
            "回到工作：約 3–6 個月後依恢復狀況逐步回到工作。",
            "術後需定期回診拍攝 X 光，追蹤矯正維持情形與骨融合狀況。",
        ],
        "recovery_en": [
            "Hospital stay: about 7–10 days, depending on the type of surgery.",
            "Getting out of bed: on the day of the first-stage anterior OLIF in staged surgery; within 24 hours after the second-stage posterior surgery; and 24–36 hours after single-stage posterior surgery.",
            "Brace: a brace may be worn for about 3 months after surgery, as assessed by the physician.",
            "Return to work: gradually after about 3–6 months, depending on recovery.",
            "Regular follow-up visits with X-rays are needed to check that the correction is maintained and the bone is fusing.",
        ],
        "risks_zh": [
            "一般脊椎手術相關風險，包括傷口癒合不良、出血、感染、神經刺激或損傷、骨融合不完全或內固定鬆動。",
            "矯正手術範圍較大，可能發生內固定相關問題、鄰近節段退化或矯正效果隨時間改變，必要時需再次手術。",
        ],
        "risks_en": [
            "General risks of spine surgery, including poor wound healing, bleeding, infection, nerve irritation or injury, incomplete bone fusion, or loosening of the implants.",
            "Because corrective surgery covers a larger area, implant-related problems, degeneration at adjacent levels, or changes in the correction over time may occur, and further surgery may be needed.",
        ],
        "warning_zh": "若術後出現發燒、傷口紅腫滲液、下肢無力或麻木加重、大小便功能異常，請儘早回門診或至急診評估。",
        "warning_en": "If fever, wound redness, swelling or discharge, increasing leg weakness or numbness, or bladder or bowel problems occur after surgery, please return to the clinic or go to the emergency department as soon as possible.",
        "images": [
            {
                "src": "images/featured/asd-preop.jpg",
                "caption_zh": "術前全脊椎前後位與側位 X 光。",
                "caption_en": "Preoperative anteroposterior and lateral whole-spine X-rays.",
            },
            {
                "src": "images/featured/asd-stage1-olif.jpg",
                "caption_zh": "第一階段側位前融合（OLIF）術後全脊椎前後位與側位 X 光。",
                "caption_en": "Anteroposterior and lateral whole-spine X-rays after the first-stage oblique lateral interbody fusion (OLIF).",
            },
            {
                "src": "images/featured/asd-stage2-postop.jpg",
                "caption_zh": "第二階段後位矯正術後全脊椎前後位與側位 X 光。",
                "caption_en": "Anteroposterior and lateral whole-spine X-rays after the second-stage posterior correction.",
            },
        ],
        "pmids": ["39241261"],
    },
}


def render_merged_sections(proc: dict, lang: str, p: str) -> str:
    zh = lang == "zh"
    L = "zh" if zh else "en"
    pubs_by_pmid = _load_publications_by_pmid()
    lis = lambda key: "".join(f"<li>{e(t)}</li>" for t in proc[f"{key}_{L}"])
    intro = proc.get(f"procedure_intro_{L}") or ""
    intro_html = f"<p>{e(intro)}</p>" if intro else ""
    figs = []
    for img in proc["images"]:
        cap = img["caption_" + L]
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
        links = _pub_link_html(paper)
        meta = " · ".join(x for x in [str(paper.get("year") or ""), paper.get("journal", "")] if x)
        pub_items.append(f"""        <li class="featured-pub">
          <div class="featured-pub-title">{e(paper.get("title", ""))}</div>
          <div class="featured-pub-authors">{e(zh_authors(paper.get("authors", "")) if zh else paper.get("authors", ""))}</div>
          <div class="featured-pub-meta">{e(meta)}{(" · " + links) if links else ""}</div>
        </li>""")
    h = (lambda a, b: a if zh else b)
    pubs_html = ""
    if pub_items:
        pubs_html = f"""
    <section class="section">
      <h2>{e(h("相關論文", "Related Publications"))}</h2>
      <ol class="featured-pubs">
{chr(10).join(pub_items)}
      </ol>
    </section>"""
    return f"""
    <section class="section">
      <h2>{e(proc["title_" + L])}</h2>
      <div class="featured-prose"><p>{e(proc["summary_" + L])}</p></div>
    </section>

    <section class="section">
      <h2>{e(h("適合哪些病人", "Who May Benefit (Indications)"))}</h2>
      <ul class="feature-points">
        {lis("indications")}
      </ul>
    </section>

    <section class="section">
      <h2>{e(h("手術怎麼做", "How the Surgery Is Performed"))}</h2>
      <div class="featured-prose">{intro_html}</div>
      <ul class="feature-points">
        {lis("procedure")}
      </ul>
    </section>

    <section class="section">
      <h2>{e(h("優點", "Advantages"))}</h2>
      <ul class="feature-points">
        {lis("advantages")}
      </ul>
    </section>

    <section class="section">
      <h2>{e(h("術後恢復與住院", "Recovery and Hospital Stay"))}</h2>
      <ul class="feature-points">
        {lis("recovery")}
      </ul>
    </section>

    <section class="section">
      <h2>{e(h("可能的風險", "Potential Risks and Limitations"))}</h2>
      <ul class="feature-points">
        {lis("risks")}
      </ul>
    </section>

    <section class="section">
      <h2>{e(h("圖片", "Clinical Images and Diagrams"))}</h2>
      <p class="featured-img-hint">{e(h("點選圖片可另開視窗檢視完整解析度。", "Select any image to open it at full resolution."))}</p>
      <div class="featured-gallery">
{chr(10).join(figs)}
      </div>
    </section>{pubs_html}
"""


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
        merged = MERGED_PROCEDURES.get(slug)
        if merged:
            image = merged["card_image"]
            alt_zh, alt_en = merged["card_alt_zh"], merged["card_alt_en"]
        if slug == "minimally-invasive-fusion":
            # Tim 2027-01-02: card shows the tubular retractor and MIS-TLIF postoperative X-rays.
            image = "images/featured/mis-lumbar-card.jpg"
            alt_zh = "微創腰椎脊椎融合手術：管狀撐開器與 MIS-TLIF 術後正面、側面 X 光"
            alt_en = "Minimally invasive lumbar spinal fusion: tubular retractor and postoperative anteroposterior and lateral X-rays after MIS-TLIF"
            sum_zh = "經小切口以管狀撐開器進行腰椎減壓與融合，並以經皮骨釘固定。"
            sum_en = "Lumbar decompression and fusion through small incisions with a tubular retractor, fixed with percutaneous pedicle screws."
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
    # Tim 2027-01-02: cervical, thoracic, lumbar first, then the rest.
    items.extend(featured_kao.card(proc, lang) for proc in featured_kao.PAGES)
    order = ["cervical-surgery", "thoracic-interbody-debridement", "minimally-invasive-fusion", "olif",
             "endoscopic-decompression", "spinal-infection", "scoliosis-kyphosis-correction",
             "reconstruction", "revision-surgery"]
    items.sort(key=lambda it: order.index(it["slug"]) if it["slug"] in order else len(order))
    return items, details


ZH_AUTHOR_NAMES = {
    "Fu TS": "傅再生", "Lai PL": "賴伯亮", "Tsai TT": "蔡宗廷", "Chen LH": "陳力輝",
    "Niu CC": "牛自健", "Hsieh MK": "謝明凱", "Yu CW": "游家偉", "Kao FC": "高福成",
    "Chiu PY": "邱炳燁", "Yeh YC": "葉祐成", "Hu YH": "胡永學", "Luo AJ": "羅安志",
    "Chen WJ": "陳文哲", "Li YD": "李昀達", "Liao JC": "廖仁宗",
}


def zh_authors(authors: str) -> str:
    parts = [a.strip() for a in authors.split(";") if a.strip()]
    return "、".join(ZH_AUTHOR_NAMES.get(a, a) for a in parts)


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
        lead = "林口長庚脊椎科是全台灣最大的脊椎專科團隊。這裡介紹本科常規執行的特色手術，包括手術方式、臨床經驗與本科發表的研究成果，供國內外醫師參考與交流。"
    else:
        eyebrow = "Featured Procedures"
        h1 = "Featured Spine Procedures"
        lead = "The Spine Division of Linkou Chang Gung Memorial Hospital is the largest dedicated spine team in Taiwan. These pages present the specialized procedures we routinely perform, with surgical techniques, clinical experience and our published research, for physicians in Taiwan and abroad."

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
        if zh:
            authors = zh_authors(authors)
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
    for proc in featured_kao.PAGES:
        out.append(
            (
                f'featured/{proc["slug"]}/',
                "featured/",
                lambda lang, _p=proc: featured_kao.render(_p, lang),
                f'{proc["title"][0]}｜特色手術｜林口長庚脊椎科',
                f'{proc["title"][1]} | Featured Procedures | Linkou Spine Division',
                proc["summary"][0],
                proc["summary"][1],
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
    if slug == "thoracic-interbody-debridement":
        return render_thoracic(lang)
    if slug == "minimally-invasive-fusion":
        return render_mis_lumbar(lang)
    merged_html = ""
    if slug in MERGED_PROCEDURES:
        merged_html = render_merged_sections(MERGED_PROCEDURES[slug], lang, _prefix(lang, f"featured/{slug}/"))
    return f"""
  <section class="page-hero"><div class="wrap">
    <p class="eyebrow">{e(eyebrow)}</p>
    <h1>{title}</h1>
  </div></section>
  <main id="content"><div class="wrap">
    <section class="{cls}">{content}</section>{merged_html}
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
    _write_endo_redirects()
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


def _write_endo_redirects() -> None:
    # Tim 2027-01-02 17:23: old endoscopic page removed; keep the URL pointing to 高福成's page.
    for lang in ("zh", "en"):
        base = "" if lang == "zh" else "en/"
        target = f"/{base}featured/endoscopic-decompression/"
        dest = ROOT / f"{base}featured/endoscopic-spine-surgery/index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(f"""<!DOCTYPE html>
<html lang="{'zh-Hant' if lang == 'zh' else 'en'}">
<head>
  <meta charset="utf-8">
  <meta name="robots" content="noindex">
  <link rel="canonical" href="https://linkouspine.com{target}">
  <meta http-equiv="refresh" content="0; url={target}">
  <script>location.replace("{target}");</script>
</head>
<body>
</body>
</html>
""", encoding="utf-8")


# Thoracic interbody debridement page, written from two division papers (Tim, 2027-01-02):
#   Kao FC, Thapa SB, Lu ML, Tsai TT, et al. Formosan J Musculoskelet Disord. 2014;5(2):59-67.
#   Kao FC, Tsai TT, et al. Medicine. 2017;96(42):e8352. (CC BY 4.0; figures 1 and 2 reused with credit)
THORACIC = {
    "lead_zh": "以單一次的後方手術，清除胸椎感染病灶、重建椎體間並以骨釘固定。",
    "lead_en": "A single posterior operation to clear the infected thoracic disc, rebuild the interbody space and stabilize the spine with screws.",
    "overview_zh": [
        "胸椎感染性脊椎椎間盤炎若需要手術，傳統方式多經前側開胸清創並重建，常需再加後方骨釘固定。開胸手術時間較長，術後需放置胸管，也較容易發生肺部併發症。",
        "本科發表的兩篇論文評估單階段後方手術：肋橫突切除術（costotransversectomy）與經椎間孔胸椎椎體間清創融合術（TTIDF）。兩種方式都從背部一個切口，一次完成清創、椎體間植骨與骨釘固定，不需開胸。",
    ],
    "overview_en": [
        "When thoracic infective spondylodiscitis needs surgery, the traditional approach is anterior debridement and reconstruction through the chest, often combined with posterior screw fixation. Thoracotomy takes longer, requires a chest tube afterwards, and carries a higher risk of lung complications.",
        "Two papers from our division evaluated single-stage posterior surgery: costotransversectomy and transforaminal thoracic interbody debridement and fusion (TTIDF). Both complete debridement, interbody bone grafting and screw fixation through one incision in the back, in a single operation, without opening the chest.",
    ],
    "indications_zh": [
        "胸椎感染性脊椎椎間盤炎，合併椎間周圍膿瘍。",
        "椎體持續破壞造成脊椎不穩定。",
        "背痛難以忍受，或抗生素等藥物治療效果不佳。",
        "致病菌不明，需要手術取得組織培養。",
    ],
    "indications_en": [
        "Thoracic infective spondylodiscitis with an abscess around the disc.",
        "Spinal instability caused by progressive destruction of the vertebral bodies.",
        "Intractable back pain, or poor response to antibiotics and other medical treatment.",
        "An unknown pathogen, when surgery is needed to obtain tissue for culture.",
    ],
    "common_zh": "病人俯臥，從背部正中一個切口進入。先在病灶上下一至兩個節段置入椎弓根骨釘；再依骨破壞程度、硬膜外膿瘍與神經根症狀選擇進入的一側，徹底清除感染的椎間盤與壞死組織，並以大量生理食鹽水沖洗。清創後的椎間空隙植入骨材，完成椎體間融合。",
    "common_en": "The patient lies face down, and the surgeon works through one midline incision in the back. Pedicle screws are first placed one or two levels above and below the lesion. The side of approach is chosen according to the extent of bone destruction, epidural abscess and nerve root symptoms. The infected disc and dead tissue are thoroughly removed and the area is irrigated with a large amount of saline. Bone graft is then packed into the space left by debridement to achieve interbody fusion.",
    "costo_title_zh": "肋橫突切除術（costotransversectomy）",
    "costo_title_en": "Costotransversectomy",
    "costo_zh": [
        "切除病灶處的橫突與部分肋骨（肋骨頭），經胸膜外的後外側路徑到達感染的椎間盤，器械操作位置離硬膜囊較遠。",
        "可利用切除的橫突與肋骨頭做成自體骨粒，植入清創後的椎間空隙。",
        "保留椎板、棘突與小面關節。",
    ],
    "costo_en": [
        "The transverse process and part of the rib (the rib head) at the affected level are removed, and the infected disc is reached posterolaterally through the space outside the pleura, so the instruments work farther from the dural sac.",
        "The removed transverse process and rib head can be made into autologous bone chips and packed into the debrided disc space.",
        "The laminae, spinous processes and facet joints are preserved.",
    ],
    "ttidf_title_zh": "經椎間孔胸椎椎體間清創融合術（TTIDF）",
    "ttidf_title_en": "Transforaminal thoracic interbody debridement and fusion (TTIDF)",
    "ttidf_zh": [
        "經椎間孔到達感染的椎間盤，做法與腰椎經椎間孔手術相似，學習曲線較短。",
        "不切除病灶處的肋骨與橫突，不進入胸膜外空間，因此醫源性氣胸與胸膜損傷的風險較低，軟組織與骨質破壞也較少。",
        "徹底清創後，自體骨粒可能不足以完成椎體間融合，需另取異體骨或髂骨自體骨。",
    ],
    "ttidf_en": [
        "The infected disc is reached through the neural foramen, similar to the transforaminal approach in the lumbar spine, and the learning curve is shorter.",
        "The rib and transverse process at the affected level are not removed and the space outside the pleura is not entered, so the risk of pneumothorax and pleural injury is lower, with less soft-tissue and bone damage.",
        "After radical debridement, autologous bone chips may not be enough for interbody fusion, so allograft or autologous iliac bone graft is needed.",
    ],
    "results_intro_zh": "以下數字均出自本科發表的兩篇論文。",
    "results_intro_en": "All figures below are taken from the two papers published by our division.",
    "stats_zh": [
        ("205.9 分鐘", "單階段後方手術平均手術時間（前側清創加後方固定為 374 分鐘）"),
        ("40.3 天", "單階段後方手術平均住院天數（前側清創加後方固定為 49.1 天）"),
        ("17／18", "單階段後方手術病人術後 6 個月達到穩定融合（完全融合 11 人、部分融合 6 人）"),
        ("8.0 → 3.4", "單階段後方手術病人平均背痛分數（VAS）"),
    ],
    "stats_en": [
        ("205.9 min", "Mean operating time, single-stage posterior surgery (374 min for anterior debridement with posterior fixation)"),
        ("40.3 days", "Mean hospital stay, single-stage posterior surgery (49.1 days for anterior debridement with posterior fixation)"),
        ("17/18", "Patients with single-stage posterior surgery who had stable fusion at 6 months (solid fusion 11, partial union 6)"),
        ("8.0 → 3.4", "Mean back pain score (VAS), single-stage posterior surgery"),
    ],
    "results_zh": [
        "2014 年研究：11 位胸椎感染性脊椎椎間盤炎病人接受單階段肋橫突切除術。術後第 7 天，平均 CRP 由 166.2 降至 77.5，白血球由 13.7 降至 10.7。平均駝背角度由術前 23.1° 改善為術後 3 個月 14.7°；功能障礙指數（ODI）由術前 68.5% 改善為出院時 53.3%。術後 6 個月電腦斷層顯示 7 人完全融合、4 人部分融合，追蹤期間沒有感染復發。",
        "2017 年研究：25 位化膿性胸椎脊椎椎間盤炎病人，其中 18 人接受單階段後方手術（肋橫突切除術 10 人、TTIDF 8 人），7 人接受前側清創重建加後方固定。後方手術組平均手術時間 205.9 分鐘、住院 40.3 天，均明顯短於前側加後方組的 374 分鐘與 49.1 天；兩組出血量相近。",
        "後方手術組術後 2 週平均 CRP 由 147.9 mg/L 降至 66.3 mg/L，術中培養陽性率 83.3%，出院時 18 人感染都已控制。1 位 TTIDF 病人追蹤時感染復發，追加 4 週抗生素後改善。術前 8 人為 ASIA D、10 人為 ASIA E，術後 3 個月內全部恢復為 ASIA E，沒有術中神經損傷。",
        "後方手術組術後 6 個月電腦斷層：完全融合 11 人、部分融合 6 人、未融合 1 人。平均駝背角度由 23.1° 改善為 15.9°。平均背痛分數（VAS）由 8.0 降至 3.4，ODI 由 68.9 降至術後 3 個月 47.7。後方手術組術後當天即可嘗試坐起與下床；前側加後方組需等術後第 3 至 4 天移除胸管後才能嘗試下床。後方手術組沒有重大併發症或呼吸問題；前側加後方組有 2 人術後肺塌陷併發燒。",
    ],
    "results_en": [
        "2014 study: 11 patients with thoracic infective spondylodiscitis underwent single-stage costotransversectomy. On postoperative day 7, mean CRP fell from 166.2 to 77.5, and the white blood cell count fell from 13.7 to 10.7. The mean kyphosis angle improved from 23.1° before surgery to 14.7° at 3 months, and the Oswestry Disability Index (ODI) improved from 68.5% before surgery to 53.3% at discharge. CT at 6 months showed solid fusion in 7 patients and partial union in 4, with no recurrence of infection during follow-up.",
        "2017 study: of 25 patients with pyogenic thoracic spondylodiscitis, 18 had single-stage posterior surgery (costotransversectomy 10, TTIDF 8) and 7 had anterior debridement and reconstruction with posterior fixation. The posterior group had a mean operating time of 205.9 minutes and a mean hospital stay of 40.3 days, both significantly shorter than 374 minutes and 49.1 days in the anterior-plus-posterior group; blood loss was similar.",
        "In the posterior group, mean CRP fell from 147.9 mg/L to 66.3 mg/L at 2 weeks, the intraoperative culture rate was 83.3%, and infection had subsided in all 18 patients by discharge. One TTIDF patient had recurrent infection during follow-up, which resolved after an additional 4 weeks of antibiotics. Before surgery, 8 patients were ASIA D and 10 were ASIA E; all were ASIA E within 3 months, and there were no intraoperative nerve injuries.",
        "CT at 6 months in the posterior group showed solid fusion in 11 patients, partial union in 6 and nonunion in 1. The mean kyphosis angle improved from 23.1° to 15.9°. The mean back pain score (VAS) fell from 8.0 to 3.4, and the ODI fell from 68.9 to 47.7 at 3 months. Patients in the posterior group could try sitting up and getting out of bed on the day of surgery, whereas patients in the anterior-plus-posterior group could not try until the chest tube was removed on day 3 or 4. The posterior group had no major complications or respiratory problems; 2 patients in the anterior-plus-posterior group developed lung atelectasis with fever.",
    ],
    "recovery_zh": [
        "術後依培養結果與感染科建議使用抗生素。2017 年研究中，化膿性感染先以靜脈抗生素治療約 4 週，再改口服抗生素，總療程至少 3 個月。",
        "下床活動時配戴背架至少 3 個月，術後 1、3、6 個月回診，之後每年追蹤。",
        "術後 6 個月以電腦斷層檢查融合情形。",
    ],
    "recovery_en": [
        "Antibiotics are given after surgery according to culture results and the advice of infectious disease specialists. In the 2017 study, pyogenic infection was first treated with about 4 weeks of intravenous antibiotics, followed by oral antibiotics, for at least 3 months in total.",
        "Patients wear a brace when walking for at least 3 months, and are followed up at 1, 3 and 6 months and then yearly.",
        "Fusion is checked with CT 6 months after surgery.",
    ],
    "risks_zh": [
        "後方路徑的操作空間較小，前方脊椎的視野不如前側手術清楚，操作時較需注意脊髓與胸膜。",
        "後方手術無法放入前側支撐性大塊骨移植，嚴重骨質疏鬆者需由醫師評估固定範圍。",
        "感染可能持續或復發，需要調整抗生素或再次手術。",
    ],
    "risks_en": [
        "The working space of the posterior approaches is small, and the front of the spine is seen less clearly than with anterior surgery, so care is needed around the spinal cord and pleura.",
        "A large anterior strut bone graft cannot be placed through the posterior approaches. In patients with severe osteoporosis, the surgeon assesses the extent of fixation.",
        "Infection may persist or recur and may require a change of antibiotics or further surgery.",
    ],
    "warning_zh": "術後或追蹤期間若出現持續發燒、背痛明顯加劇、傷口紅腫滲液，或下肢無力加重等情形，必要的時候可以先到門診或急診。",
    "warning_en": "If persistent fever, markedly worsening back pain, wound redness, swelling or discharge, or increasing leg weakness occurs after surgery or during follow-up, visit the outpatient clinic or emergency department if needed.",
    "images": [
        {
            "src": "images/featured/thoracic-approach-diagram.jpg",
            "caption_zh": "兩種後方手術路徑示意。（A、B）TTIDF：經椎間孔到達感染的椎間盤。（C、D）肋橫突切除術：切除肋骨頭與橫突後到達病灶，器械操作位置離硬膜囊較遠。圖片來源：Kao et al., Medicine, 2017（CC BY 4.0）。",
            "caption_en": "The two posterior approaches. (A, B) TTIDF: the infected disc is reached through the neural foramen. (C, D) Costotransversectomy: the rib head and transverse process are removed to reach the lesion, so the instruments work farther from the dural sac. Image source: Kao et al., Medicine, 2017 (CC BY 4.0).",
        },
        {
            "src": "images/featured/thoracic-costotransversectomy-case.jpg",
            "caption_zh": "肋橫突切除術病例：胸椎第 6–7 節化膿性脊椎椎間盤炎。（A）術前 X 光顯示終板破壞與局部駝背；（B、C）磁振造影顯示椎旁膿瘍與椎體訊號變化；（D）肋橫突切除術併胸椎第 4–9 節後方固定；（E、F）術後 6 個月電腦斷層顯示骨皮質連續、骨小樑跨越病灶，已完全融合。圖片來源：Kao et al., Medicine, 2017（CC BY 4.0）。",
            "caption_en": "Costotransversectomy case: pyogenic spondylodiscitis at T6–7. (A) Preoperative X-ray shows endplate destruction and local kyphosis. (B, C) MRI shows a paraspinal abscess and vertebral signal change. (D) Costotransversectomy with posterior fixation from T4 to T9. (E, F) CT at 6 months shows solid fusion with continuous cortex and trabeculae across the affected segments. Image source: Kao et al., Medicine, 2017 (CC BY 4.0).",
        },
        {
            "src": "images/featured/thoracic-ttidf-case.jpg",
            "caption_zh": "TTIDF 病例：胸椎第 9–10 節化膿性脊椎椎間盤炎。（G）術前 X 光顯示嚴重終板破壞與不穩定；（H、I）顯影磁振造影顯示椎間盤破壞，以及椎體與椎旁組織顯影增強；（J）TTIDF 併胸椎第 7–12 節後方固定；（K、L）術後 6 個月電腦斷層顯示明顯骨橋與完全融合。圖片來源：Kao et al., Medicine, 2017（CC BY 4.0）。",
            "caption_en": "TTIDF case: pyogenic spondylodiscitis at T9–10. (G) Preoperative X-ray shows severe endplate destruction and instability. (H, I) Contrast MRI shows disc destruction and enhancement of the vertebral bodies and paravertebral tissue. (J) TTIDF with posterior fixation from T7 to T12. (K, L) CT at 6 months shows an obvious bony bridge and solid fusion. Image source: Kao et al., Medicine, 2017 (CC BY 4.0).",
        },
    ],
    "refs_note_zh": "以下為本科發表的論文。",
    "refs_note_en": "Papers published by our division.",
    "refs_zh": [
        "高福成（第一作者）、Thapa SB、Lu ML、蔡宗廷（通訊作者）、賴伯亮、牛自健、陳力輝、陳文哲. Costotransversectomy approach for treatment of thoracic spine infection. Formosan Journal of Musculoskeletal Disorders. 2014;5(2):59-67.",
        "高福成（共同第一作者）、蔡宗廷（共同第一作者、通訊作者）、牛自健、賴伯亮、陳力輝、陳文哲. One-stage posterior approaches for treatment of thoracic spinal infection: Transforaminal and costotransversectomy, compared with anterior approach with posterior instrumentation. Medicine. 2017;96(42):e8352.",
    ],
    "refs_en": [
        "Kao FC, Thapa SB, Lu ML, Tsai TT (corresponding author), Lai PL, Niu CC, Chen LH, Chen WJ. Costotransversectomy approach for treatment of thoracic spine infection. Formosan Journal of Musculoskeletal Disorders. 2014;5(2):59-67.",
        "Kao FC (co-first author), Tsai TT (co-first author, corresponding author), Niu CC, Lai PL, Chen LH, Chen WJ. One-stage posterior approaches for treatment of thoracic spinal infection: Transforaminal and costotransversectomy, compared with anterior approach with posterior instrumentation. Medicine. 2017;96(42):e8352.",
    ],
}


def _thoracic_figure(img: dict, lang: str, p: str) -> str:
    cap = img["caption_zh"] if lang == "zh" else img["caption_en"]
    src = p + img["src"]
    return f"""      <figure class="featured-figure">
        <img src="{e(src)}" alt="{e(cap)}" loading="lazy">
        <figcaption>{e(cap)}</figcaption>
      </figure>"""


def render_thoracic(lang: str) -> str:
    zh = lang == "zh"
    L = "zh" if zh else "en"
    t = THORACIC
    p = _prefix(lang, "featured/thoracic-interbody-debridement/")
    h = lambda a, b: a if zh else b
    lis = lambda key: "".join(f"<li>{e(x)}</li>" for x in t[key + "_" + L])
    paras = "".join(f"<p>{e(x)}</p>" for x in t["overview_" + L])
    stats = "".join(f'<div class="featured-stat"><strong>{e(v)}</strong><span>{e(l)}</span></div>' for v, l in t["stats_" + L])
    figs = t["images"]
    refs = "".join(f'        <li class="featured-pub"><div class="featured-pub-title">{e(r)}</div></li>\n' for r in t["refs_" + L])
    return f"""
  <section class="page-hero"><div class="wrap">
    <p class="eyebrow">{h("特色手術", "Featured Procedures")}</p>
    <h1>{h("胸椎椎體間清創減壓手術", "Thoracic Interbody Debridement and Decompression")}</h1>
    <p>{e(t["lead_" + L])}</p>
  </div></section>
  <main id="content"><div class="wrap">
    <section class="section">
      <h2>{h("手術簡介", "Overview")}</h2>
      <div class="featured-prose">{paras}</div>
    </section>

    <section class="section">
      <div class="featured-gallery">
{_thoracic_figure(figs[0], lang, p)}
      </div>
    </section>

    <section class="section">
      <h2>{h("適用情況", "When Surgery May Be Needed")}</h2>
      <ul class="feature-points">{lis("indications")}</ul>
    </section>

    <section class="section">
      <h2>{h("手術方式", "How the Surgery Is Performed")}</h2>
      <div class="featured-prose"><p>{e(t["common_" + L])}</p></div>
      <h3>{e(t["costo_title_" + L])}</h3>
      <ul class="feature-points">{lis("costo")}</ul>
      <h3>{e(t["ttidf_title_" + L])}</h3>
      <ul class="feature-points">{lis("ttidf")}</ul>
    </section>

    <section class="section">
      <h2>{h("研究結果", "Study Results")}</h2>
      <div class="featured-prose"><p>{e(t["results_intro_" + L])}</p></div>
      <div class="featured-stats">{stats}</div>
      <ul class="feature-points">{lis("results")}</ul>
      <div class="featured-gallery">
{_thoracic_figure(figs[1], lang, p)}
{_thoracic_figure(figs[2], lang, p)}
      </div>
    </section>

    <section class="section">
      <h2>{h("術後照護", "After Surgery")}</h2>
      <ul class="feature-points">{lis("recovery")}</ul>
    </section>

    <section class="section">
      <h2>{h("限制與風險", "Limitations and Risks")}</h2>
      <ul class="feature-points">{lis("risks")}</ul>
    </section>

    <section class="section">
      <h2>{h("參考文獻", "References")}</h2>
      <div class="featured-prose"><p>{e(t["refs_note_" + L])}</p></div>
      <ol class="featured-pubs">
{refs}      </ol>
    </section>
  </div></main>
"""


# Minimally invasive lumbar spinal fusion page, rewritten from division papers (Tim, 2027-01-02),
# keeping the content 邱炳燁 contributed (MERGED_PROCEDURES["minimally-invasive-fusion"]).
#   Hung SF, ..., Tsai TT, ..., Kao FC. Sci Rep. 2021;11:12783. (CC BY 4.0; figures 1 and 2 reused with credit)
#   Lu ML, ..., Niu CC. Global Spine J. 2022;12(6):1192-1198. (CC BY-NC-ND 4.0; text only)
# Operative photos and X-rays: division lecture 陳文鈐, 骨科北區月會, 2016-07-30, MIS TLIF.
MIS_LUMBAR = {
    "lead_zh": "經由小切口與管狀撐開器進行腰椎減壓與椎體間融合，並以經皮骨釘固定，減少背部肌肉的剝離。",
    "lead_en": "Lumbar decompression and interbody fusion through small incisions with a tubular retractor, fixed with percutaneous pedicle screws, with less stripping of the back muscles.",
    "overview_zh": [
        "腰椎椎間盤突出、椎管狹窄或脊椎滑脫，若經保守治療後症狀仍明顯，可能需要手術。本科會先評估單純減壓是否足夠；需要增加脊椎穩定度時，會一併進行融合手術。",
        "微創腰椎脊椎融合手術以較小的傷口處理退化性腰椎疾病，重點是最小化肌肉與韌帶組織的破壞。術式包括微創經椎間孔腰椎椎體間融合術（MIS-TLIF）與後外側融合術（PLF）；斜外側腰椎椎體間融合術（OLIF）則從腹部側邊進入，保留背部肌肉。",
        "對於椎間盤突出、椎管狹窄或脊椎滑脫，適合者也可考慮人工椎間盤置換。",
    ],
    "overview_en": [
        "If lumbar disc herniation, spinal stenosis or spondylolisthesis remains clearly symptomatic after conservative treatment, surgery may be needed. We first assess whether decompression alone is sufficient. Fusion is added when the spine needs additional stability.",
        "Minimally invasive lumbar spinal fusion treats degenerative lumbar disease through smaller incisions, with the focus on minimizing damage to muscles and ligaments. Techniques include minimally invasive transforaminal lumbar interbody fusion (MIS-TLIF) and posterolateral fusion (PLF). Oblique lumbar interbody fusion (OLIF) approaches the disc from the side of the abdomen and leaves the back muscles intact.",
        "For disc herniation, spinal stenosis or spondylolisthesis, artificial disc replacement is also an option for suitable patients.",
    ],
    "indications_zh": [
        "退化性腰椎疾病，例如腰椎椎間盤突出、腰椎管狹窄或腰椎滑脫，經藥物、復健等保守治療一段時間後症狀仍明顯者。",
        "出現下肢放射痛、麻木、無力，或因神經壓迫而行走距離受限者。",
        "部分脊椎感染，經評估適合以微創方式處理者。",
    ],
    "indications_en": [
        "Degenerative lumbar conditions, such as lumbar disc herniation, lumbar spinal stenosis or lumbar spondylolisthesis, with symptoms that remain significant after a period of conservative treatment such as medication and rehabilitation.",
        "Radiating leg pain, numbness or weakness, or walking distance limited by nerve compression.",
        "Selected spinal infections assessed as suitable for minimally invasive treatment.",
    ],
    "common_zh": "微創脊椎手術以較小的傷口處理退化性腰椎疾病，重點是最小化肌肉與韌帶組織的破壞。手術時經由小切口置入管狀撐開器，在顯微鏡或放大設備輔助下，清除壓迫神經的椎間盤或骨刺；若需要融合，可經由相同路徑植入椎體間支架並以骨釘固定。傷口大小：每個小切口約 2.5–4 公分；手術時間約 1.5–2 小時，實際情況依手術節段數與術式而定。可依病情選擇單純減壓或融合固定。",
    "common_en": "Minimally invasive spine surgery treats degenerative lumbar disease through smaller incisions, with the focus on minimizing damage to muscles and ligaments. A tubular retractor is placed through a small incision, and the disc or bone spurs compressing the nerves are removed with the help of a microscope or magnification. If fusion is needed, an interbody cage can be inserted through the same route and secured with pedicle screws. Incision size: about 2.5–4 cm for each small incision. The operation takes about 1.5–2 hours, depending on the number of levels and the technique. Decompression alone or fusion with fixation can be chosen according to the condition.",
    "mistlif_title_zh": "微創經椎間孔腰椎椎體間融合術（MIS-TLIF）",
    "mistlif_title_en": "Minimally invasive transforaminal lumbar interbody fusion (MIS-TLIF)",
    "mistlif_zh": [
        "病人俯臥，以 X 光定位手術節段後，從症狀側以單側旁正中（Wiltse）路徑進入。",
        "以可擴張的管狀撐開器撐開皮膚、軟組織與背部肌肉，露出小面關節。",
        "切除部分椎板與小面關節，直接減壓神經根；取下的骨頭保留作為自體骨移植。",
        "處理終板後，植入填有自體骨與去礦化骨基質的椎體間融合器。整個過程在手術顯微鏡下進行。",
        "完成後，兩側以經皮骨釘固定。",
    ],
    "mistlif_en": [
        "The patient lies face down. After the level is located with X-ray, a unilateral paramedian (Wiltse) approach is made on the symptomatic side.",
        "Expandable tubular retractors hold back the skin, soft tissue and back muscles to expose the facet joint.",
        "Part of the lamina and the facet joint are removed to decompress the nerve roots directly. The removed bone is kept as autograft.",
        "After the endplates are prepared, an interbody cage filled with autograft and demineralized bone matrix is inserted. The whole procedure is done under a surgical microscope.",
        "Bilateral percutaneous pedicle screws are then placed for fixation.",
    ],
    "olif_title_zh": "斜外側腰椎椎體間融合術（OLIF）",
    "olif_title_en": "Oblique lumbar interbody fusion (OLIF)",
    "olif_zh": [
        "病人側躺，左側朝上，在腹部側邊做一個約 4–6 公分的切口。",
        "經腹膜後腔，從大血管與腰大肌之間的斜向通道到達椎間盤，不需剝離背部肌肉。",
        "切除椎間盤並處理終板後，植入填有異體骨的椎體間融合器。椎間高度恢復、神經孔擴大，達到間接減壓。",
        "再以側方皮質骨釘固定。",
    ],
    "olif_en": [
        "The patient lies on the side with the left side up, and an incision of about 4–6 cm is made on the side of the abdomen.",
        "Through the retroperitoneal space, the disc is reached by the oblique corridor between the major blood vessels and the psoas muscle, without stripping the back muscles.",
        "After discectomy and endplate preparation, an interbody cage filled with allograft bone is inserted. Restoring disc height and enlarging the neural foramen achieves indirect decompression.",
        "Lateral cortical screw fixation is then applied.",
    ],
    "results_intro_zh": "本科 2021 年的研究比較單節退化性腰椎病變接受 MIS-TLIF（41 人）與 OLIF（21 人）的結果，追蹤至少 2 年。",
    "results_intro_en": "A 2021 study from our division compared single-level degenerative lumbar disease treated with MIS-TLIF (41 patients) and OLIF (21 patients), with at least 2 years of follow-up.",
    "stats_zh": [
        ("167.32 ml", "MIS-TLIF 平均出血量"),
        ("90.48 ml", "OLIF 平均出血量"),
        ("36／41", "MIS-TLIF 術後 24 個月完全融合"),
        ("19／21", "OLIF 術後 24 個月完全融合"),
    ],
    "stats_en": [
        ("167.32 ml", "Mean blood loss, MIS-TLIF"),
        ("90.48 ml", "Mean blood loss, OLIF"),
        ("36/41", "MIS-TLIF solid fusion at 24 months"),
        ("19/21", "OLIF solid fusion at 24 months"),
    ],
    "results_zh": [
        "MIS-TLIF 平均手術時間 136.38 分鐘、出血量 167.32 ml、住院 6.39 天；OLIF 分別為 93.95 分鐘、90.48 ml、4.05 天，OLIF 的手術時間、出血量與住院天數都較少。",
        "兩組術後腿痛都明顯改善：術後腿痛 VAS 由術前 6.32 降至 0.85（MIS-TLIF），由 6.00 降至 0.75（OLIF）。術後 6 個月，MIS-TLIF 的 ODI 由 69.71 降至 48.2，OLIF 由 66.35 降至 33.05；OLIF 的背痛與 ODI 改善較多。",
        "術後 24 個月，MIS-TLIF 有 36／41 人、OLIF 有 19／21 人完全融合。MIS-TLIF 有 11／41 人、OLIF 有 5／21 人出現融合器下沉或骨釘周圍透亮。",
        "MIS-TLIF 術後節段前凸角由 17.12° 降至 12.71°；OLIF 由 14.75° 增至 18.40°，OLIF 恢復腰椎前凸較好。",
        "併發症：3 位 MIS-TLIF 病人術後及術後 6 個月有下肢疼痛；8 位 OLIF 病人術後第一個月出現同側大腿無力或麻木，其中 2 位在術後 6 個月仍有麻木。兩組都沒有動脈損傷或硬膜撕裂。",
        "本科 2022 年的研究比較微創與傳統開放腰椎融合手術，術後 1 年微創組 25 人、開放組 21 人完成追蹤。兩組功能分數都明顯改善，但兩組之間的臨床結果與背部肌肉表現沒有顯著差異；術後 12 個月，兩組背部肌肉表現都比術前差。",
    ],
    "results_en": [
        "MIS-TLIF had a mean operating time of 136.38 minutes, blood loss of 167.32 ml and hospital stay of 6.39 days; for OLIF the figures were 93.95 minutes, 90.48 ml and 4.05 days. Operating time, blood loss and hospital stay were all lower with OLIF.",
        "Leg pain improved markedly in both groups: postoperative leg pain VAS fell from 6.32 to 0.85 (MIS-TLIF) and from 6.00 to 0.75 (OLIF). At 6 months, ODI fell from 69.71 to 48.2 after MIS-TLIF and from 66.35 to 33.05 after OLIF; back pain and ODI improved more after OLIF.",
        "At 24 months, 36 of 41 MIS-TLIF patients and 19 of 21 OLIF patients had solid fusion. Cage subsidence or a screw halo sign was seen in 11 of 41 MIS-TLIF patients and 5 of 21 OLIF patients.",
        "Segmental lordosis after MIS-TLIF decreased from 17.12° to 12.71°, while after OLIF it increased from 14.75° to 18.40°; OLIF restored lumbar lordosis better.",
        "Complications: 3 MIS-TLIF patients had lower limb pain after surgery and at 6 months. 8 OLIF patients had weakness or numbness of the thigh on the operated side in the first month, and 2 of them still had numbness at 6 months. Neither group had arterial injury or dural tear.",
        "A 2022 study from our division compared minimally invasive and conventional open lumbar fusion. At 1 year, 25 patients in the minimally invasive group and 21 in the open group completed follow-up. Functional scores improved significantly in both groups, but clinical outcomes and back muscle performance did not differ significantly between the groups. At 12 months, back muscle performance was poorer than before surgery in both groups.",
    ],
    "recovery_zh": [
        "傷口較小，對背部肌肉的剝離較少，有助於術後恢復。",
        "術後 24 小時內即可移除所有管路、下床活動並進行肌力訓練；術後 1–2 天即可出院。",
        "本科研究中，病人術後穿著背架 3 個月，並定期回診追蹤融合情形。",
    ],
    "recovery_en": [
        "Smaller incisions and less stripping of the back muscles help recovery after surgery.",
        "Within 24 hours after surgery, all tubes and drains can be removed and patients can get out of bed and begin strength training. Patients can go home 1–2 days after surgery.",
        "In our division's studies, patients wore a brace for 3 months after surgery and returned regularly for follow-up of fusion.",
    ],
    "risks_zh": [
        "一般脊椎手術相關風險，包括傷口癒合不良、出血、感染、神經刺激或損傷。",
        "若有進行融合，可能發生骨融合不完全或內固定鬆動；症狀也可能因鄰近節段退化而再次出現。軟組織破壞小，可減少未來鄰近節病變（adjacent segment disease）之機會。",
        "MIS-TLIF 術後節段前凸可能減少；OLIF 可能出現同側大腿暫時性無力或麻木。",
    ],
    "risks_en": [
        "General risks of spine surgery, including poor wound healing, bleeding, infection, and nerve irritation or injury.",
        "If fusion is performed, incomplete bone fusion or loosening of the implants may occur. Symptoms may also return because of degeneration at adjacent levels. Less soft-tissue damage can reduce the chance of future adjacent segment disease.",
        "Segmental lordosis may decrease after MIS-TLIF. OLIF may cause temporary weakness or numbness of the thigh on the operated side.",
    ],
    "warning_zh": "若術後出現發燒、傷口紅腫滲液、下肢無力或麻木加重、大小便功能異常，必要的時候可以先到門診或急診。",
    "warning_en": "If fever, wound redness, swelling or discharge, increasing leg weakness or numbness, or bladder or bowel problems occur after surgery, visit the outpatient clinic or emergency department if needed.",
    "images_top": [
        {
            "src": "images/featured/mis-lumbar-incisions.jpg",
            "caption_zh": "微創腰椎融合手術的兩個小切口，每個約 3–4 公分。",
            "caption_en": "The two small incisions of minimally invasive lumbar fusion, each about 3–4 cm.",
        },
        {
            "src": "images/featured/mis-lumbar-tubular-retractor.jpg",
            "caption_zh": "經小切口置入管狀撐開器，撐開肌肉後進行減壓與融合。",
            "caption_en": "A tubular retractor placed through a small incision holds the muscles apart for decompression and fusion.",
        },
    ],
    "images_case": [
        {
            "src": "images/featured/mis-lumbar-mistlif-xray-case.jpg",
            "caption_zh": "MIS-TLIF 病例：左為術前正面 X 光；中、右為術後正面與側面 X 光，可見椎體間融合器與經皮骨釘固定。",
            "caption_en": "MIS-TLIF case: preoperative anteroposterior X-ray (left) and postoperative anteroposterior and lateral X-rays (middle and right), showing the interbody cage and percutaneous pedicle screw fixation.",
        },
        {
            "src": "images/featured/mis-lumbar-closed-incisions.jpg",
            "caption_zh": "MIS-TLIF 縫合後的小切口。",
            "caption_en": "The small incisions of MIS-TLIF after closure.",
        },
        {
            "src": "images/featured/mis-lumbar-sr2021-mistlif-case.jpg",
            "caption_zh": "MIS-TLIF 病例：L4–5 退化性滑脫併椎管狹窄。（A、B）術前 X 光；（C）術前磁振造影；（D、E）術後側面與正面 X 光；（F、G）最後追蹤時的融合器下沉（黑箭頭）與骨釘周圍透亮（白箭頭）。圖片來源：Hung et al., Scientific Reports, 2021（CC BY 4.0）。",
            "caption_en": "MIS-TLIF case: degenerative spondylolisthesis with spinal stenosis at L4–5. (A, B) Preoperative X-rays. (C) Preoperative MRI. (D, E) Postoperative lateral and anteroposterior X-rays. (F, G) Cage subsidence (black arrows) and screw halo sign (white arrows) at the last follow-up. Image source: Hung et al., Scientific Reports, 2021 (CC BY 4.0).",
        },
        {
            "src": "images/featured/mis-lumbar-sr2021-olif-case.jpg",
            "caption_zh": "OLIF 病例：L4–5 退化性滑脫併椎管狹窄。（A、B）術前 X 光；（C）術前磁振造影；（D、E）術後 X 光，可見側方骨釘固定；（F、G）最後追蹤 X 光。圖片來源：Hung et al., Scientific Reports, 2021（CC BY 4.0）。",
            "caption_en": "OLIF case: degenerative spondylolisthesis with spinal stenosis at L4–5. (A, B) Preoperative X-rays. (C) Preoperative MRI. (D, E) Postoperative X-rays showing lateral screw fixation. (F, G) X-rays at the last follow-up. Image source: Hung et al., Scientific Reports, 2021 (CC BY 4.0).",
        },
    ],
    "images_chiu": [
        {
            "src": "images/featured/mis-tlif-preop.jpg",
            "caption_zh": "L4–5 退化性腰椎滑脫接受微創經椎間孔腰椎融合術（MIS-TLIF），術前腰椎正面及側面 X 光。",
            "caption_en": "L4–5 degenerative spondylolisthesis treated with minimally invasive transforaminal lumbar interbody fusion (MIS-TLIF): preoperative anteroposterior and lateral lumbar X-rays.",
        },
        {
            "src": "images/featured/mis-tlif-postop.jpg",
            "caption_zh": "L4–5 退化性腰椎滑脫接受微創經椎間孔腰椎融合術（MIS-TLIF），術後腰椎正面及側面 X 光對照，展示滑脫復位、椎間高度重建與微創骨釘及融合器穩定固定。",
            "caption_en": "L4–5 degenerative spondylolisthesis treated with MIS-TLIF: postoperative anteroposterior and lateral lumbar X-rays showing reduction of the slip, restored disc height, and stable fixation with minimally invasive screws and an interbody cage.",
        },
    ],
    "images_scar": [
        {
            "src": "images/featured/mis-lumbar-scars-v2.jpg",
            "caption_zh": "MIS-TLIF 術後傷口癒合後，背部兩側各留下小疤痕。",
            "caption_en": "After MIS-TLIF, a small scar remains on each side of the back once the wounds have healed.",
        },
    ],
    "refs_note_zh": "以下為本科發表的論文。",
    "refs_note_en": "Papers published by our division.",
    "refs_zh": [
        "Hung SF（第一作者）、廖仁宗、蔡宗廷、李昀達、邱炳燁、謝明凱、高福成（通訊作者）. Comparison of outcomes between indirect decompression of oblique lumbar interbody fusion and MIS-TLIF in one single-level lumbar spondylosis. Scientific Reports. 2021;11:12783.",
        "Lu ML（第一作者）、鄭智修、陳文鈐、傅千育、牛自健（通訊作者）. Comparisons of Lumbar Muscle Performance Between Minimally-Invasive and Open Lumbar Fusion Surgery at 1-Year Follow-Up. Global Spine Journal. 2022;12(6):1192-1198.",
    ],
    "refs_en": [
        "Hung SF (first author), Liao JC, Tsai TT, Li YD, Chiu PY, Hsieh MK, Kao FC (corresponding author). Comparison of outcomes between indirect decompression of oblique lumbar interbody fusion and MIS-TLIF in one single-level lumbar spondylosis. Scientific Reports. 2021;11:12783.",
        "Lu ML (first author), Cheng CH, Chen WC, Fu CJ, Niu CC (corresponding author). Comparisons of Lumbar Muscle Performance Between Minimally-Invasive and Open Lumbar Fusion Surgery at 1-Year Follow-Up. Global Spine Journal. 2022;12(6):1192-1198.",
    ],
}


def render_mis_lumbar(lang: str) -> str:
    zh = lang == "zh"
    L = "zh" if zh else "en"
    t = MIS_LUMBAR
    p = _prefix(lang, "featured/minimally-invasive-fusion/")
    h = lambda a, b: a if zh else b
    lis = lambda key: "".join(f"<li>{e(x)}</li>" for x in t[key + "_" + L])
    paras = "".join(f"<p>{e(x)}</p>" for x in t["overview_" + L])
    stats = "".join(f'<div class="featured-stat"><strong>{e(v)}</strong><span>{e(l)}</span></div>' for v, l in t["stats_" + L])
    gal = lambda key: "\n".join(_thoracic_figure(img, lang, p) for img in t[key])
    refs = "".join(f'        <li class="featured-pub"><div class="featured-pub-title">{e(r)}</div></li>\n' for r in t["refs_" + L])
    return f"""
  <section class="page-hero"><div class="wrap">
    <p class="eyebrow">{h("特色手術", "Featured Procedures")}</p>
    <h1>{h("微創腰椎脊椎融合手術", "Minimally Invasive Lumbar Spinal Fusion")}</h1>
    <p>{e(t["lead_" + L])}</p>
  </div></section>
  <main id="content"><div class="wrap">
    <section class="section">
      <h2>{h("手術簡介", "Overview")}</h2>
      <div class="featured-prose">{paras}</div>
    </section>

    <section class="section">
      <div class="featured-gallery">
{gal("images_top")}
      </div>
    </section>

    <section class="section">
      <h2>{h("適用情況", "When Surgery May Be Needed")}</h2>
      <ul class="feature-points">{lis("indications")}</ul>
    </section>

    <section class="section">
      <h2>{h("手術方式", "How the Surgery Is Performed")}</h2>
      <div class="featured-prose"><p>{e(t["common_" + L])}</p></div>
      <h3>{e(t["mistlif_title_" + L])}</h3>
      <ul class="feature-points">{lis("mistlif")}</ul>
      <h3>{e(t["olif_title_" + L])}</h3>
      <ul class="feature-points">{lis("olif")}</ul>
      <div class="featured-gallery">
{gal("images_case")}
      </div>
      <div class="featured-gallery">
{gal("images_chiu")}
      </div>
    </section>

    <section class="section">
      <h2>{h("研究結果", "Study Results")}</h2>
      <div class="featured-prose"><p>{e(t["results_intro_" + L])}</p></div>
      <div class="featured-stats">{stats}</div>
      <ul class="feature-points">{lis("results")}</ul>
    </section>

    <section class="section">
      <h2>{h("術後照護", "After Surgery")}</h2>
      <ul class="feature-points">{lis("recovery")}</ul>
      <div class="featured-gallery">
{gal("images_scar")}
      </div>
    </section>

    <section class="section">
      <h2>{h("限制與風險", "Limitations and Risks")}</h2>
      <ul class="feature-points">{lis("risks")}</ul>
    </section>

    <section class="section">
      <h2>{h("參考文獻", "References")}</h2>
      <div class="featured-prose"><p>{e(t["refs_note_" + L])}</p></div>
      <ol class="featured-pubs">
{refs}      </ol>
    </section>
  </div></main>
"""
