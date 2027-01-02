"""Standalone featured-procedure pages from 高福成's physician-confirmed second-round documents (2027-01-02).
Tim 2027-01-02: create new pages; do not merge these into existing pages.
"""

from html import escape as e

# Reference: authors as (name, role flags), citation remainder.
FIRST, COFIRST, CORR = 1, 2, 4
F = FIRST
CF = COFIRST
C = CORR

REFS = {
    "hung2021": (
        [("Hung SF", F), ("Liao JC", 0), ("Tsai TT", 0), ("Li YD", 0), ("Chiu PY", 0), ("Hsieh MK", 0), ("Kao FC", C)],
        "Comparison of outcomes between indirect decompression of oblique lumbar interbody fusion and MIS-TLIF in one single-level lumbar spondylosis. Scientific Reports. 2021;11:12783.",
    ),
    "hung2024": (
        [("Hung SF", F), ("Tsai TT", 0), ("Wang SF", 0), ("Hsieh MK", 0), ("Kao FC", C)],
        "Additional cement augmentation reduces cage subsidence and improves clinical outcomes in oblique lumbar interbody fusion combined with anterolateral screw fixation. Current Problems in Surgery. 2024;61(2):101441.",
    ),
    "kao2025": (
        [("Kao FC", CF), ("Hung SF", CF), ("Hsu YP", 0), ("Tsai TT", 0), ("Wu HK", 0), ("Cheng MT", 0), ("Hsueh KK", 0), ("Lin PY", 0), ("Yu CH", C)],
        "Comparison of midterm outcomes between biportal endoscopic transforaminal lumbar interbody fusion and oblique lumbar interbody fusion with lateral vertebral body screw fixation for single level spondylolisthesis. BMC Musculoskeletal Disorders. 2025;26(1):1025.",
    ),
    "wang2021": (
        [("Wang SF", CF), ("Hung SF", CF), ("Tsai TT", 0), ("Li YD", 0), ("Chiu PY", 0), ("Hsieh MK", 0), ("Kao FC", C)],
        "Better Functional Outcome and Pain Relief in the Far-Lateral-Outside-in Percutaneous Endoscopic Transforaminal Discectomy. Journal of Pain Research. 2021;14:3927-3934.",
    ),
    "lai2021": (
        [("Lai PJ", CF), ("Wang SF", CF), ("Tsai TT", 0), ("Li YD", 0), ("Chiu PY", 0), ("Hsieh MK", 0), ("Kao FC", C)],
        "Percutaneous Endoscopic Interbody Debridement and Fusion for Pyogenic Lumbar Spondylodiskitis: Surgical Technique and the Comparison With Percutaneous Endoscopic Drainage and Debridement. Neurospine. 2021;18(4):891-902.",
    ),
    "wang2022": (
        [("Wang SF", F), ("Tsai TT", 0), ("Li YD", 0), ("Chiu PY", 0), ("Hsieh MK", 0), ("Liao JC", 0), ("Lai PL", 0), ("Kao FC", C)],
        "Percutaneous Endoscopic Interbody Debridement and Fusion (PEIDF) Decreases Risk of Sepsis and Mortality in Treating Infectious Spondylodiscitis for Patients with Poor Physical Status, a Retrospective Cohort Study. Biomedicines. 2022;10(7):1659.",
    ),
}

PAGES = [
    {
        "slug": "olif",
        "title": ("斜側位腰椎椎間融合手術（OLIF）", "Oblique Lumbar Interbody Fusion (OLIF)"),
        "summary": (
            "由側腹小切口進入，不剝離背部肌肉，撐開椎間隙並固定腰椎。",
            "Access through a small incision in the side of the abdomen, without dissecting the back muscles, to restore disc height and stabilize the lumbar spine.",
        ),
        "card": "images/featured/olif-card.jpg",
        "indications": [
            ("第 2 至第 5 腰椎之間的退化性脊椎滑脫。", "Degenerative spondylolisthesis between L2 and L5."),
            ("腰椎椎管狹窄，造成坐骨神經痛，或走一段路就腳痠麻、需要休息（間歇性跛行）。", "Lumbar spinal stenosis causing sciatica, or leg aching and numbness after walking a certain distance that requires rest (intermittent claudication)."),
            ("椎間盤退化合併脊椎不穩定，造成活動時下背痛。", "Disc degeneration with spinal instability, causing low back pain during activity."),
            ("上述症狀持續至少 6 週，且非手術治療效果不佳。", "The above symptoms have persisted for at least 6 weeks with an inadequate response to nonoperative treatment."),
        ],
        "indications_note": [],
        "procedure": [
            ("採左側朝上的側躺姿勢，以 X 光透視確認手術節段。在左前側腹部切開約 4 至 6 公分，逐層撥開腹部肌肉，從大血管與腰大肌之間的空隙到達椎間盤。清除椎間盤後，放入填有異體骨的椎間融合器，把椎間隙撐高、神經孔擴大，間接減輕神經壓迫，不需切除後方椎板。最後由同一側以螺釘固定；部分病人會在椎體內加打骨水泥，以增加支撐力。手術以單節為主，目前平均約 54 至 97 分鐘，實際時間依節段數與病況而異。",
             "The patient is placed in the lateral decubitus position with the left side up, and the operative level is confirmed by fluoroscopy. An incision of approximately 4 to 6 cm is made in the left anterolateral abdomen, and the abdominal muscles are separated layer by layer to reach the intervertebral disc through the space between the great vessels and the psoas major. After the disc is removed, an interbody cage filled with allograft bone is inserted to restore disc height and enlarge the neural foramen, providing indirect neural decompression without removing the posterior lamina. Finally, ipsilateral screw fixation is performed; in some patients, bone cement is also injected into the vertebral bodies to increase support. The procedure is mainly performed at a single level and currently takes an average of approximately 54 to 97 minutes; the actual time depends on the number of levels and the patient's condition."),
        ],
        "advantages": [
            ("出血較少、手術時間較短：長庚 2021 年單節手術研究中，OLIF 組（21 例）平均出血 90.5 毫升、手術 94.0 分鐘；微創經椎間孔融合手術（MIS-TLIF）組（41 例）為 167.3 毫升、136.4 分鐘。",
             "Less blood loss and shorter operative time: In a 2021 Chang Gung study of single-level surgery, the OLIF group (21 patients) had a mean blood loss of 90.5 mL and a mean operative time of 94.0 minutes, compared with 167.3 mL and 136.4 minutes in the minimally invasive transforaminal lumbar interbody fusion (MIS-TLIF) group (41 patients)."),
            ("保留背部肌肉，背痛改善較多：同一研究術後 6 個月的背痛分數（VAS，0 至 10 分）為 0.75 分，MIS-TLIF 組為 3.95 分；平均住院 4.05 天，MIS-TLIF 組為 6.39 天。",
             "Preservation of the back muscles and greater improvement in back pain: In the same study, the back pain score (VAS, 0 to 10) at 6 months after surgery was 0.75, compared with 3.95 in the MIS-TLIF group. The mean hospital stay was 4.05 days, compared with 6.39 days in the MIS-TLIF group."),
            ("融合率與內視鏡融合手術相近：2025 年研究中，OLIF 組（34 例）術後 24 個月完全融合率為 91.2%，雙通道內視鏡融合手術（BE-TLIF）組（30 例）為 93.3%，差異未達統計顯著。OLIF 手術時間較短，但出血量較多（108.5 比 32.3 毫升）。",
             "Fusion rate comparable to endoscopic fusion: In a 2025 study, the complete fusion rate at 24 months after surgery was 91.2% in the OLIF group (34 patients) and 93.3% in the biportal endoscopic transforaminal lumbar interbody fusion (BE-TLIF) group (30 patients); the difference was not statistically significant. OLIF had a shorter operative time but greater blood loss (108.5 vs. 32.3 mL)."),
            ("骨水泥強化可減少融合器下沉：2024 年研究中，加打骨水泥組（26 例）的融合器下沉率為 7.7%，未加打組（37 例）為 37.8%。",
             "Cement augmentation reduces cage subsidence: In a 2024 study, the cage subsidence rate was 7.7% in the cement augmentation group (26 patients) and 37.8% in the group without cement augmentation (37 patients)."),
        ],
        "advantages_note": [
            ("以上皆為回溯性研究，病例數不多，個別病人的結果可能不同。",
             "All of the above are retrospective studies with a limited number of cases; outcomes may vary among individual patients."),
        ],
        "recovery": [
            ("術後隔天即可下床。研究中的平均住院天數約為 4 至 5 天。術後需穿戴護腰約 3 個月。文書工作術後即可恢復，粗重工作需等 3 個月。術後定期回診，以 X 光追蹤融合情形。",
             "Patients can get out of bed on the day after surgery. The mean hospital stay in the studies was approximately 4 to 5 days. A lumbar brace is worn for approximately 3 months after surgery. Desk work can be resumed after surgery, whereas heavy physical work should wait 3 months. Regular postoperative follow-up is arranged to monitor fusion with X-rays."),
        ],
        "risks": [
            ("大腿麻木或無力：手術側的大腿前側可能暫時麻木或無力。2021 年研究中，21 例有 8 例在術後第一個月出現，6 個月後仍有 2 例感到麻木。",
             "Thigh numbness or weakness: Temporary numbness or weakness may occur in the anterior thigh on the operative side. In the 2021 study, 8 of 21 patients developed these symptoms during the first postoperative month, and 2 still had numbness after 6 months."),
            ("融合器下沉：可能使背痛或坐骨神經痛復發。2024 年研究中，未加打骨水泥的 37 例有 5 例因此再次手術。2025 年研究發現，吸菸者的下沉風險較高。",
             "Cage subsidence: This may cause recurrent back pain or sciatica. In the 2024 study, 5 of 37 patients without cement augmentation underwent reoperation for this reason. The 2025 study found a higher risk of subsidence in smokers."),
            ("其他風險與限制：包括大血管、輸尿管或交感神經受傷、腹膜後血腫、暫時性腸蠕動變慢、傷口感染與骨頭未癒合。大血管與腰大肌之間的空隙太窄時，可能不適合這項手術，術前需以影像評估。",
             "Other risks and limitations: These include injury to the great vessels, ureter, or sympathetic nerves; retroperitoneal hematoma; transient slowing of intestinal motility; wound infection; and nonunion. This procedure may not be suitable when the space between the great vessels and the psoas major is too narrow, so preoperative imaging assessment is required."),
        ],
        "images": [
            ("olif-1-postop-lateral.jpg", "圖 1 術後一年腰椎側面 X 光：第 4、5 腰椎單節 OLIF，由側邊以螺釘固定。", "Figure 1. Lateral lumbar X-ray one year after surgery: single-level L4–5 OLIF with lateral screw fixation."),
            ("olif-2-preop-lateral.jpg", "圖 2 術前腰椎側面 X 光。", "Figure 2. Preoperative lateral lumbar X-ray."),
            ("olif-3-intraop.jpg", "圖 3 手術中以 X 光透視確認融合器與螺釘的位置。", "Figure 3. Intraoperative fluoroscopy confirming the positions of the cage and screws."),
            ("olif-4-postop-ap.jpg", "圖 4 術後一年腰椎正面 X 光。", "Figure 4. Anteroposterior lumbar X-ray one year after surgery."),
            ("olif-5-wound.jpg", "圖 5 OLIF 術後的側腹部傷口，切開約 4 至 6 公分。尺標單位為公分。", "Figure 5. Lateral abdominal wound after OLIF; the incision is approximately 4 to 6 cm. The ruler is marked in centimeters."),
        ],
        "refs": ["hung2021", "hung2024", "kao2025"],
    },
    {
        "slug": "endoscopic-decompression",
        "title": ("脊椎內視鏡手術", "Endoscopic Spine Surgery"),
        "summary": (
            "經一或兩個小切口放入內視鏡，清除壓迫，鬆開神經。",
            "An endoscope is introduced through one or two small incisions to remove compressive tissue and free the nerves.",
        ),
        "card": "images/featured/endoscopy-card.jpg",
        "indications": [
            ("腰椎椎間盤突出，坐骨神經痛持續至少 6 週，且非手術治療效果不佳。", "Lumbar disc herniation with sciatica persisting for at least 6 weeks and an inadequate response to nonoperative treatment."),
            ("腰椎椎管或側隱窩狹窄，走一段路就腳痠麻、需要休息（間歇性跛行）。", "Lumbar spinal canal or lateral recess stenosis causing leg aching and numbness after walking a certain distance that requires rest (intermittent claudication)."),
            ("頸椎椎間孔狹窄，壓迫神經根。", "Cervical foraminal stenosis compressing a nerve root."),
            ("單節腰椎化膿性感染（椎間盤與相鄰椎體發炎），背痛嚴重、致病菌不明，或藥物治療效果不佳。", "Single-level pyogenic lumbar infection (inflammation of the intervertebral disc and adjacent vertebral bodies) with severe back pain, an unidentified causative organism, or an inadequate response to medication."),
        ],
        "indications_note": [
            ("脊椎明顯不穩定、嚴重變形，或再次手術且沾黏嚴重時，可能需要考慮其他手術方式。", "Other surgical approaches may need to be considered in cases of marked spinal instability, severe deformity, or revision surgery with severe adhesions."),
        ],
        "procedure": [
            ("病人趴臥，先以 X 光透視確認手術節段。醫師依病灶位置選擇入路：經椎間孔入路由後外側進入，常用於椎間盤突出，可在局部麻醉下進行；經椎板間入路由後方進入，可處理椎間盤突出與椎管狹窄，需全身麻醉。",
             "The patient lies prone, and the operative level is first confirmed by fluoroscopy. The surgeon selects the approach according to the location of the lesion. The transforaminal approach enters from the posterolateral side, is commonly used for disc herniation, and can be performed under local anesthesia. The interlaminar approach enters from the posterior side, can be used to treat disc herniation and spinal canal stenosis, and requires general anesthesia."),
            ("單通道手術的鏡頭與器械共用一個小切口；雙通道手術（UBE）則由兩個小切口分別放入。手術中持續沖水保持視野清楚，醫師看著螢幕取出突出的椎間盤，或磨除壓迫神經的骨頭與黃韌帶。若合併脊椎不穩定，部分病人可在內視鏡下同時進行椎間融合。",
             "In uniportal surgery, the endoscope and instruments share one small incision; in biportal surgery (UBE), they are inserted separately through two small incisions. Continuous irrigation keeps the field clear during surgery. Watching the monitor, the surgeon removes the herniated disc or grinds away the bone and ligamentum flavum compressing the nerves. If spinal instability is also present, some patients can undergo concurrent endoscopic interbody fusion."),
            ("內視鏡也可用於部分腰椎感染：經小切口取出感染組織送檢，並清除壞死的椎間盤；需要時可同時植骨，並經皮打入螺釘固定。",
             "Endoscopy can also be used for selected lumbar infections: infected tissue is obtained through a small incision for laboratory testing, and necrotic disc tissue is removed. When needed, bone grafting and percutaneous screw fixation can be performed at the same time."),
        ],
        "advantages": [
            ("出血少、住院短：長庚 2021 年單節椎間盤突出研究中，經椎間孔內視鏡組（69 例）平均出血 7.5 毫升、住院 1.5 天；顯微椎間盤切除組（86 例）為 30.5 毫升、2.4 天。平均手術時間為 59.4 與 69.6 分鐘，差異未達統計顯著。",
             "Less blood loss and shorter hospital stay: In a 2021 Chang Gung study of single-level disc herniation, the transforaminal endoscopic group (69 patients) had a mean blood loss of 7.5 mL and a mean hospital stay of 1.5 days, compared with 30.5 mL and 2.4 days in the microdiscectomy group (86 patients). Mean operative times were 59.4 and 69.6 minutes, respectively; the difference was not statistically significant."),
            ("術後背痛較輕：同一研究中，術後第一天的背痛分數（VAS，0 至 10 分）為 1.54 分，顯微手術組為 3.63 分。兩組的腿痛改善程度相近。",
             "Less postoperative back pain: In the same study, the back pain score (VAS, 0 to 10) on the first day after surgery was 1.54, compared with 3.63 in the microsurgery group. The degree of improvement in leg pain was similar between the two groups."),
            ("傷口問題較少：同一研究中，內視鏡組沒有傷口癒合不良，顯微手術組有 14 例。",
             "Fewer wound problems: In the same study, there were no cases of poor wound healing in the endoscopic group, compared with 14 cases in the microsurgery group."),
            ("也可用於部分腰椎感染：2022 年研究比較身體狀況較差的單節腰椎感染病人，內視鏡清創融合組（15 例）的出血、輸血與術後敗血症都少於開放手術組（29 例）。",
             "Also applicable to selected lumbar infections: A 2022 study compared patients with poor physical status and single-level lumbar infection. Blood loss, blood transfusion, and postoperative sepsis were all lower in the endoscopic debridement and fusion group (15 patients) than in the open surgery group (29 patients)."),
        ],
        "advantages_note": [
            ("以上皆為回溯性研究；兩篇 2021 年研究所比較的手術，都由不同醫師執行，個別病人的結果可能不同。",
             "All of the above are retrospective studies. In both 2021 studies, the compared procedures were performed by different surgeons. Outcomes may vary among individual patients."),
        ],
        "recovery": [
            ("單純內視鏡減壓手術後，當天即可下床。研究中的平均住院天數約為 1.5 天。術後需穿戴護腰約 3 個月。文書工作術後即可恢復，粗重工作需等 3 個月。若同時進行融合，骨頭需要數個月才會長牢，活動限制較多。",
             "After endoscopic decompression alone, patients can get out of bed on the same day. The mean hospital stay in the study was approximately 1.5 days. A lumbar brace is worn for approximately 3 months after surgery. Desk work can be resumed after surgery, whereas heavy physical work should wait 3 months. If fusion is also performed, the bone takes several months to heal securely, and activity restrictions are greater."),
            ("因感染接受手術的病人，術後仍需抗生素治療；研究中的總療程至少 3 個月。",
             "Patients who undergo surgery for infection still require postoperative antibiotic treatment; the total course in the study was at least 3 months."),
        ],
        "risks": [
            ("椎間盤再次突出：2021 年椎間盤突出研究中，內視鏡組 69 例有 4 例在術後 3 個月至 1 年間因復發再次手術，顯微手術組為 0 例。",
             "Recurrent disc herniation: In the 2021 disc herniation study, 4 of 69 patients in the endoscopic group underwent reoperation for recurrence between 3 months and 1 year after surgery, compared with none in the microsurgery group."),
            ("硬膜破損、硬膜外血腫或神經症狀：可能出現姿勢性頭痛、劇烈疼痛、新的麻木或無力；少數與沖洗水壓有關，嚴重時可能抽搐。",
             "Dural tear, epidural hematoma, or neurologic symptoms: Positional headache, severe pain, or new numbness or weakness may occur. A small number of cases are related to irrigation pressure; severe cases may involve seizures."),
            ("感染可能需要再次手術：2021 年感染研究中，清創融合組 12 例有 1 例、單純清創引流組 15 例有 7 例後來再次手術。",
             "Infection may require reoperation: In the 2021 infection study, subsequent reoperation was required for 1 of 12 patients in the debridement and fusion group and 7 of 15 patients in the debridement and drainage group."),
            ("其他風險與限制：包括感染、椎間盤殘留與暫時性感覺異常。手術視野較小，必要時需改變手術方式。",
             "Other risks and limitations: These include infection, residual disc tissue, and transient sensory abnormalities. The surgical field is small, and the surgical approach must be changed when necessary."),
        ],
        "images": [
            ("endoscopy-1-scene.jpg", "圖 1 脊椎內視鏡手術實景：一手持鏡、一手操作器械，醫師看著螢幕手術。", "Figure 1. Endoscopic spine surgery in progress: one hand holds the endoscope and the other operates an instrument while the surgeon watches the monitor."),
            ("endoscopy-2-approaches.jpg", "圖 2 兩種常用入路示意圖。左：經椎間孔。右：經椎板之間。未依實際比例。", "Figure 2. Diagram of the two commonly used approaches. Left: transforaminal. Right: interlaminar. Not to scale."),
            ("endoscopy-3-fluoroscopy.jpg", "圖 3 術中 X 光定位。A：導針到達椎間孔附近。B：逐步擴大椎間孔。C：放入工作套管。D：器械經內視鏡通道伸入。", "Figure 3. Intraoperative fluoroscopic localization. A: The guide needle reaches the vicinity of the foramen. B: Progressive enlargement of the foramen. C: Insertion of the working cannula. D: An instrument is introduced through the endoscopic channel."),
            ("endoscopy-4-views.jpg", "圖 4 內視鏡手術畫面。A 至 C：腰椎經椎間孔椎間盤切除（A 術中內視鏡畫面；B 夾取椎間盤；C 椎間盤清除完畢後，神經放鬆）。D 至 F：腰椎後位內視鏡減壓。G 至 I：頸椎後位內視鏡減壓。", "Figure 4. Endoscopic surgical views. A–C: Lumbar transforaminal discectomy (A, intraoperative endoscopic view; B, grasping the disc; C, relaxed nerve after completion of discectomy). D–F: Lumbar posterior endoscopic decompression. G–I: Cervical posterior endoscopic decompression."),
            ("endoscopy-5-infection.jpg", "圖 5 內視鏡治療腰椎感染：A 清除感染的椎間盤；B 取出的組織送病理與細菌檢查；C、D 以 X 光確認不同方向的清創位置。（圖片出處：以原始影像重新排版，原圖刊於 Lai PJ, et al. Neurospine 2021，圖 1；CC BY-NC 4.0）",
             "Figure 5. Endoscopic treatment of lumbar infection: A, removal of the infected disc; B, retrieved tissue sent for pathological and microbiological examination; C and D, X-rays confirming the debridement positions in different directions. (Image source: rearranged from the original images, originally published as Figure 1 in Lai PJ, et al., Neurospine 2021; CC BY-NC 4.0)"),
        ],
        "refs": ["wang2021", "lai2021", "wang2022", "kao2025"],
    },
]


def citation(key, lang, zh_names):
    authors, rest = REFS[key]
    zh = lang == "zh"
    names = []
    for name, role in authors:
        labels = []
        if role & CF:
            labels.append("共同第一作者" if zh else "co-first author")
        elif role & F:
            labels.append("第一作者" if zh else "first author")
        if role & C:
            labels.append("通訊作者" if zh else "corresponding author")
        n = zh_names.get(name, name) if zh else name
        if labels:
            n += ("（" + "、".join(labels) + "）") if zh else " (" + ", ".join(labels) + ")"
        names.append(n)
    return ("、" if zh else ", ").join(names) + ". " + rest


def card(proc, lang):
    i = 0 if lang == "zh" else 1
    cap = proc["images"][0][1 + i]
    return {
        "slug": proc["slug"],
        "title": proc["title"][i],
        "summary": proc["summary"][i],
        "image": proc["card"],
        "alt": cap[3:] if i == 0 else cap[len("Figure 1. "):],
    }


STYLE = """<style>
.featured-kao .section + .section { margin-top: 0; }
.featured-kao .featured-figure img { width: 100%; height: auto; max-height: 780px; object-fit: contain; }
.featured-kao .featured-portrait { background: var(--navy-soft); }
.featured-kao .featured-notes { margin-top: 16px; }
</style>"""


def render(proc, lang):
    from featured_render import _prefix, ZH_AUTHOR_NAMES
    zh = lang == "zh"
    i = 0 if zh else 1
    p = _prefix(lang, f'featured/{proc["slug"]}/')

    def paras(key):
        return "".join(f"<p>{e(x[i])}</p>" for x in proc[key])

    def bullets(key):
        out = []
        for x in proc[key]:
            s = x[i]
            sep = "：" if zh else ": "
            if key in ("advantages", "risks") and sep in s:
                head, tail = s.split(sep, 1)
                if True:
                    # OLIF indications are not split here; risk and advantage items begin with labels.
                    out.append(f"<li><strong>{e(head)}</strong>{sep}{e(tail)}</li>")
                    continue
            out.append(f"<li>{e(s)}</li>")
        return '<ul class="feature-points">' + "".join(out) + "</ul>"

    def notes(key):
        return f'<div class="featured-prose featured-notes">{paras(key)}</div>' if proc[key] else ""

    def section(zh_title, en_title, body):
        return f'<section class="section"><h2>{e(zh_title if zh else en_title)}</h2><div>{body}</div></section>'

    figs = []
    for n, img in enumerate(proc["images"], 1):
        name = img[0]
        if not zh and name in ("endoscopy-2-approaches.jpg", "endoscopy-4-views.jpg"):
            name = name.replace(".jpg", "-en.jpg")
        cap = img[1 + i]
        cls = "featured-figure featured-portrait" if name == "endoscopy-1-scene.jpg" else "featured-figure"
        figs.append(
            f'<figure class="{cls}"><img src="{e(p + "images/featured/" + name)}" alt="{e(cap)}" loading="lazy">'
            f"<figcaption>{e(cap)}</figcaption></figure>"
        )
    refs = "".join(
        f'<li class="featured-pub"><div class="featured-pub-title">{e(citation(k, lang, ZH_AUTHOR_NAMES))}</div></li>'
        for k in proc["refs"]
    )
    body = [
        section("適應症", "Indications", bullets("indications") + notes("indications_note")),
        section("手術方式", "Surgical Technique", f'<div class="featured-prose">{paras("procedure")}</div>'),
        section("手術優點與研究結果", "Advantages and Study Results", bullets("advantages") + notes("advantages_note")),
        section("術後恢復", "Postoperative Recovery", f'<div class="featured-prose">{paras("recovery")}</div>'),
        section("風險與限制", "Risks and Limitations", bullets("risks")),
        section("影像與手術圖片", "Images", '<div class="featured-gallery">' + "".join(figs) + "</div>"),
        section("參考文獻", "References", '<ol class="featured-pubs">' + refs + "</ol>"),
    ]
    return f"""
  {STYLE}
  <section class="page-hero"><div class="wrap">
    <p class="eyebrow">{"特色手術" if zh else "Featured Procedures"}</p>
    <h1>{e(proc["title"][i])}</h1>
    <p>{e(proc["summary"][i])}</p>
  </div></section>
  <main id="content"><div class="wrap featured-kao">
    {chr(10).join(body)}
  </div></main>
"""
