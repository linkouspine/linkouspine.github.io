#!/usr/bin/env python3
"""Generate the bilingual static site as plain HTML files."""

from __future__ import annotations

import html
import sys
import re
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import featured_render
import primer_render

ROOT = Path(__file__).resolve().parents[1]

NAV = [
    ("", "首頁", "Home"),
    ("about/", "關於脊椎科", "About"),
    ("team/", "醫師團隊", "Team"),
    ("featured/", "特色手術", "Featured Procedures"),
    ("research/", "研究與論文", "Research"),
    ("fellowship/", "研修與訪問（英文）", "Fellowship"),
    ("fellowship/past/", "歷年來訪", "Past Visitors"),
    ("gallery/", "活動剪影", "Gallery"),
    ("patients/", "病人專區", "For Patients"),
    ("primer/", "脊椎專書", "Spine Primer (Chinese)"),
    ("contact/", "聯絡與掛號", "Contact"),
]

DOCTORS = [
    {
        "id": "fu",
        "zh": "傅再生",
        "en": "Tsai-Sheng Fu, MD",
        "title_zh": "骨科部部主任、教授",
        "title_en": "Chief, Department of Orthopaedic Surgery; Professor",
        "spec_zh": [
            "下背痛及坐骨神經痛",
            "椎間盤突出症、椎管狹窄症",
            "微創脊椎手術、脊椎微創內視鏡手術",
            "骨質疏鬆症、骨水泥注射椎體成型手術",
            "脊椎側彎駝背變形矯正、脊椎骨折、感染、腫瘤治療",
            "脊椎椎間盤退化性病變及幹細胞骨再生基礎研究",
        ],
        "spec_en": [
            "Low back pain and sciatica",
            "Disc herniation and spinal stenosis",
            "Minimally invasive spine surgery and endoscopic spine surgery",
            "Osteoporosis and vertebroplasty with bone cement",
            "Correction of scoliosis and kyphosis; treatment of spinal fractures, infection and tumors",
            "Basic research on disc degeneration and stem-cell bone regeneration",
        ],
        "bio_zh": "現任林口長庚紀念醫院骨科部部長、長庚大學醫學系教授、國立清華大學醫學系合聘教授，並擔任台灣脊椎外科醫學會理事長及中華民國骨科醫學會常務理事。畢業於台北醫學大學醫學系。曾於美國史丹福大學醫學中心擔任脊椎外科研究員，曾任基隆長庚紀念醫院骨科部主任及台灣脊椎微創醫學會理事長。",
        "bio_en": "Chief of the Department of Orthopaedic Surgery at Linkou Chang Gung Memorial Hospital, Professor at Chang Gung University, and jointly appointed Professor at National Tsing Hua University. He is President of the Taiwan Spine Society and an executive director of the Taiwan Orthopaedic Association. He graduated from Taipei Medical University and trained as a spine research fellow at Stanford University Medical Center. He is a former Chief of the Department of Orthopaedic Surgery at Keelung Chang Gung Memorial Hospital and a former President of the Taiwan Society of Minimally Invasive Spine Surgery.",
        "photo": "tsai-sheng-fu.jpg",
    },
    {
        "id": "lai",
        "zh": "賴伯亮",
        "en": "Po-Liang Lai, MD, PhD",
        "title_zh": "林口長庚執行副院長、教授",
        "title_en": "Executive Vice Superintendent; Professor",
        "spec_zh": [
            "肩頸痛、下背痛與坐骨神經痛",
            "脊椎滑脫與脊椎側彎矯正",
            "椎間盤內視鏡雷射切除術及脊椎腫瘤手術",
            "骨水泥灌注治療骨質疏鬆骨折",
        ],
        "spec_en": [
            "Neck and shoulder pain, low back pain and sciatica",
            "Spondylolisthesis and scoliosis correction",
            "Endoscopic laser discectomy and spinal tumor surgery",
            "Cement augmentation for osteoporotic vertebral fractures",
        ],
        "bio_zh": "現任林口長庚執行副院長、長庚醫院教授及長庚大學醫學系兼任教授，並為骨科部脊椎科主治醫師。曾任骨科部副部主任及脊椎科科主任、骨骼關節研究中心主任。台灣大學醫學系畢業，清華大學化工研究所博士。曾於美國紐約州立大學擔任脊椎研究員，並赴韓國上溪白病院進修。",
        "bio_en": "Executive Vice Superintendent of Linkou Chang Gung Memorial Hospital, Professor at Chang Gung Hospital and adjunct Professor at Chang Gung University, and an attending physician in the Spine Division. He is a former Deputy Chief of the Department, former Chief of the Spine Division and former director of the Bone and Joint Research Center. He graduated from National Taiwan University College of Medicine and holds a PhD from National Tsing Hua University. He was a spine research fellow at the State University of New York and completed further training at Sanggye Paik Hospital in Korea.",
        "photo": "po-liang-lai.jpg",
    },
    {
        "id": "tsai",
        "zh": "蔡宗廷",
        "en": "Tsung-Ting Tsai, MD, PhD",
        "title_zh": "骨科部脊椎科主任；長庚大學醫學系教授",
        "title_en": "Chief, Spine Division, Department of Orthopaedic Surgery; Professor, School of Medicine, Chang Gung University",
        "spec_zh": [
            "微創與椎間盤手術",
            "脊椎退化手術",
            "骨質疏鬆及脊椎骨折、骨水泥椎體強化手術",
            "脊椎腫瘤及感染手術",
            "複雜脊椎手術與重建",
        ],
        "spec_en": [
            "Minimally invasive spine and disc surgery",
            "Degenerative spine surgery",
            "Osteoporosis, spinal fractures and vertebral augmentation with bone cement",
            "Spinal tumor and infection surgery",
            "Complex spine surgery and reconstruction",
        ],
        "bio_zh": "擔任台灣脊椎外科醫學會、台灣微創脊椎醫學會、台灣骨鬆肌少關節防治學會及台灣骨科研究學會理事。中國醫藥學院醫學系畢業，長庚大學臨床醫學研究所博士。曾赴美國 Thomas Jefferson University Hospital 進修兩年，2018 至 2024 年擔任林口長庚骨骼關節研究中心主任。研究領域包括脊椎感染、椎間盤再生、骨科生物力學及人工智慧影像分析。自 2023 年起連續入選史丹佛大學「全球前 2% 頂尖科學家」年度科學影響力榜單，並獲得第 23 屆國家新創獎。",
        "bio_en": "He is a board member of the Taiwan Spine Society, the Taiwan Society of Minimally Invasive Spine Surgery, the Taiwan Bone Muscle Joint Total Care Association and the Taiwan Orthopaedic Research Society. He graduated from China Medical College and holds a PhD from the Graduate Institute of Clinical Medical Sciences, Chang Gung University. He completed two years of training at Thomas Jefferson University Hospital in the United States and served as Director of the Bone and Joint Research Center at Linkou Chang Gung Memorial Hospital from 2018 to 2024. His research covers spinal infection, disc regeneration, orthopaedic biomechanics and AI-based image analysis. Since 2023 he has been named each year to the Stanford/Elsevier World's Top 2% Scientists single-year impact list, and he received the 23rd National Innovation Award.",
        "photo": "tsung-ting-tsai.jpg",
    },
    {
        "id": "chen-lh",
        "zh": "陳力輝",
        "en": "Lih-Huei Chen, MD",
        "title_zh": "主治醫師、教授；骨科部前部主任、脊椎科前科主任",
        "title_en": "Attending Physician; Professor; former Chief of the Department and former Chief of the Spine Division",
        "spec_zh": [
            "椎間盤突出、脊椎滑脫、脊椎側彎等退化性病變",
            "脊椎腫瘤及感染",
            "脊椎骨折與骨質疏鬆症",
            "椎體成形術",
            "轉移性脊椎腫瘤",
        ],
        "spec_en": [
            "Disc herniation, spondylolisthesis, scoliosis and other degenerative disease",
            "Spinal tumors and infection",
            "Fractures and osteoporosis",
            "Vertebroplasty",
            "Metastatic spinal tumors",
        ],
        "bio_zh": "現任長庚醫院教授、長庚大學兼任教授及骨科部脊椎科主治醫師。曾任骨科部部主任及脊椎科科主任，並於 2010–2012 年擔任台灣脊椎外科醫學會理事長。中國醫藥學院醫學系畢業，曾於加拿大多倫多大學 Sunnybrook Medical Center 擔任研究員。",
        "bio_en": "Professor at Chang Gung Hospital, adjunct Professor at Chang Gung University, and attending physician in the Spine Division. He is a former Chief of the Department and former Chief of the Spine Division, and served as President of the Taiwan Spine Society in 2010–2012. He graduated from China Medical College and was a research fellow at Sunnybrook Medical Center, University of Toronto.",
        "photo": "lih-huei-chen.jpg",
    },
    {
        "id": "niu",
        "zh": "牛自健",
        "en": "Chi-Chien Niu, MD",
        "title_zh": "主治醫師、教授；骨科部前副部主任、脊椎科前科主任",
        "title_en": "Attending Physician; Professor; former Deputy Chief of the Department and former Chief of the Spine Division",
        "spec_zh": [
            "頸椎外科手術",
            "脊椎退化性病變、感染與腫瘤之外科治療",
            "微創脊椎外科手術",
            "人工椎間盤置換及活動保留穩定手術",
            "椎間盤軟骨細胞再生研究",
        ],
        "spec_en": [
            "Cervical spine surgery",
            "Surgery for degenerative, infectious and neoplastic spinal disease",
            "Minimally invasive spine surgery",
            "Disc arthroplasty and motion-preserving stabilization",
            "Disc chondrocyte regeneration research",
        ],
        "bio_zh": "現任長庚醫院教授、長庚大學兼任教授及骨科部脊椎科主治醫師。曾任骨科部副部主任及脊椎科科主任，並曾任台灣脊椎外科醫學會理事長、監事、理事及秘書長。台灣大學醫學系畢業。曾於美國雪城紐約州立大學醫學中心脊椎中心及美國鳳凰城貝諾神經中心擔任研究員。",
        "bio_en": "Professor at Chang Gung Hospital, adjunct Professor at Chang Gung University, and attending physician in the Spine Division. He is a former Deputy Chief of the Department and former Chief of the Spine Division, and has served as President, supervisor, director and Secretary-General of the Taiwan Spine Society. He graduated from National Taiwan University College of Medicine and was a research fellow at the Spine Center of the State University of New York Upstate Medical University in Syracuse and at the Barrow Neurological Institute in Phoenix.",
        "photo": "chi-chien-niu.jpg",
    },
    {
        "id": "hsieh",
        "zh": "謝明凱",
        "en": "Ming-Kai Hsieh, MD, PhD",
        "title_zh": "教授級主治醫師；台灣脊椎外科醫學會秘書長",
        "title_en": "Professor-level Attending Physician; Secretary-General, Taiwan Spine Society",
        "spec_zh": [
            "脊椎骨折與骨水泥手術",
            "脊椎腫瘤切除",
            "脊椎骨刺、椎間盤突出",
            "脊椎側彎、駝背及滑脫之矯正治療",
            "脊椎微創手術",
            "骨質疏鬆諮詢及治療",
            "頸椎椎間盤突出與人工椎間盤手術",
        ],
        "spec_en": [
            "Spinal fractures and cement augmentation",
            "Spinal tumor resection",
            "Spinal bone spurs and disc herniation",
            "Correction of scoliosis, kyphosis and spondylolisthesis",
            "Minimally invasive spine surgery",
            "Osteoporosis consultation and treatment",
            "Cervical disc herniation and disc arthroplasty",
        ],
        "bio_zh": "現任林口長庚骨科部脊椎科教授級主治醫師、台灣脊椎外科醫學會秘書長。中國醫藥大學醫學系畢業，台灣大學生物科技研究所博士。",
        "bio_en": "Professor-level attending physician in the Spine Division at Linkou Chang Gung and Secretary-General of the Taiwan Spine Society. He graduated from China Medical University and holds a PhD from the Institute of Biotechnology, National Taiwan University.",
        "photo": "ming-kai-hsieh.jpg",
    },
    {
        "id": "yu",
        "zh": "游家偉",
        "en": "Chia-Wei Yu, MD",
        "title_zh": "主治醫師、講師",
        "title_en": "Attending Physician; Lecturer",
        "spec_zh": [
            "脊椎骨質疏鬆相關疾病的預防、治療及手術",
            "頸椎與腰椎退化性疾病、脊椎側彎及駝背畸形",
            "胸腰椎外傷：壓迫性骨折、爆裂性骨折合併神經損傷",
            "脊椎骨骼及神經腫瘤、脊椎感染",
            "非融合式脊椎手術及人工替代骨、脊椎填充支架",
        ],
        "spec_en": [
            "Prevention, treatment and surgery for spinal osteoporosis",
            "Cervical and lumbar degenerative disease, scoliosis and kyphosis",
            "Thoracolumbar trauma: compression fractures and burst fractures with nerve injury",
            "Spinal bone and nerve tumors, and spinal infections",
            "Non-fusion spine surgery, bone substitutes and vertebral replacement cages",
        ],
        "bio_zh": "現任長庚醫院講師、林口長庚骨科部脊椎科主治醫師。台北醫學大學醫學系畢業。曾於林口長庚醫學中心擔任外科住院醫師、骨科住院醫師及骨科總醫師，並為外科及骨科專科醫師。",
        "bio_en": "Lecturer at Chang Gung Hospital and attending physician in the Spine Division, Department of Orthopaedic Surgery, at Linkou Chang Gung. He graduated from Taipei Medical University School of Medicine. At Linkou Chang Gung Medical Center he was a surgery resident, an orthopaedic resident and chief orthopaedic resident. He is board-certified in surgery and orthopaedic surgery.",
        "photo": "chia-wei-yu.jpg",
    },
    {
        "id": "kao",
        "zh": "高福成",
        "en": "Fu-Cheng Kao, MD, PhD",
        "title_zh": "骨科部脊椎科副教授級主治醫師；桃園長庚外科病房主任",
        "title_en": "Associate Professor and Attending Physician, Spine Division, Department of Orthopaedic Surgery; Chief of Surgical Wards, Taoyuan Chang Gung",
        "spec_zh": [
            "微創與內視鏡脊椎手術、斜側位腰椎融合手術（OLIF）",
            "脊椎感染手術",
            "外傷性與骨質疏鬆性脊椎骨折、骨水泥椎體強化手術",
            "退化性脊椎疾病：骨刺、椎間盤突出、下背痛及坐骨神經痛",
            "頸椎病變及退化",
            "脊椎側彎、駝背及滑脫之矯正治療",
            "脊椎腫瘤切除重建手術",
        ],
        "spec_en": [
            "Minimally invasive and endoscopic spine surgery; oblique lateral lumbar interbody fusion (OLIF)",
            "Surgery for spinal infection",
            "Traumatic and osteoporotic spinal fractures; vertebral augmentation with bone cement",
            "Degenerative spine disorders: bone spurs, disc herniation, low back pain and sciatica",
            "Cervical spine disorders and degeneration",
            "Correction of scoliosis, kyphosis and spondylolisthesis",
            "Resection and reconstruction of spinal tumors",
        ],
        "bio_zh": "現任長庚紀念醫院骨科部脊椎科副教授級主治醫師及桃園長庚紀念醫院外科病房主任，並擔任台灣脊椎外科醫學會幹事及台灣脊椎微創醫學會秘書長。長庚大學醫學系畢業，國立清華大學生醫工程與環境科學系博士。曾於 2017 年赴日本千葉大學醫院見習。研究領域包括自供電生醫感測裝置與智慧醫療感測器，曾多次獲長庚醫院優秀論文獎，2024 年獲選桃園市優良醫師，並為「椎間融合器的移除裝置」新型專利（證書號 M607118）發明人。",
        "bio_en": "Associate Professor and Attending Physician in the Spine Division, Department of Orthopaedic Surgery, Chang Gung Memorial Hospital, and Chief of Surgical Wards at Taoyuan Chang Gung Memorial Hospital. He serves as a secretary of the Taiwan Spine Society and Secretary-General of the Taiwan Society of Minimally Invasive Spine Surgery. He graduated from Chang Gung University School of Medicine and holds a PhD from the Department of Biomedical Engineering and Environmental Sciences, National Tsing Hua University. In 2017 he was an observer at Chiba University Hospital, Japan. His research covers self-powered biomedical sensing devices and smart medical sensors. He has received the Chang Gung Memorial Hospital Outstanding Paper Award several times, was named an Outstanding Physician of Taoyuan City in 2024, and is the inventor of a Taiwan utility model patent for an interbody fusion cage removal device (Certificate No. M607118).",
        "photo": "fu-cheng-kao.jpg",
    },
    {
        "id": "chiu",
        "zh": "邱炳燁",
        "en": "Ping-Yeh Chiu, MD, PhD",
        "title_zh": "副教授級主治醫師",
        "title_en": "Associate Professor and Attending Physician",
        "spec_zh": [
            "頸椎脊髓病變與頸椎手術（含椎板成形術、頸椎人工椎間盤）",
            "微創脊椎手術",
            "脊椎感染",
            "成人脊椎畸形",
            "骨質疏鬆性脊椎壓迫性骨折",
        ],
        "spec_en": [
            "Cervical myelopathy and cervical spine surgery, including laminoplasty and cervical disc arthroplasty",
            "Minimally invasive spine surgery",
            "Spinal infection",
            "Adult spinal deformity",
            "Osteoporotic vertebral compression fractures",
        ],
        "bio_zh": "現任骨科部脊椎科副教授級主治醫師，並擔任台灣脊椎微創醫學會副秘書長及台灣骨鬆肌少關節防治學會副秘書長。長庚大學醫學系畢業，國立臺灣大學應用力學研究所博士，曾任美國加州大學舊金山分校（UCSF）脊椎中心國際臨床研究員（International Clinical Fellow）。",
        "bio_en": "Associate Professor and Attending Physician in the Spine Division. He is Deputy Secretary-General of the Taiwan Society of Minimally Invasive Spine Surgery and Deputy Secretary-General of the Taiwan Bone Muscle Joint Total Care Association. He graduated from Chang Gung University School of Medicine and holds a PhD from the Institute of Applied Mechanics, National Taiwan University, and completed an International Clinical Fellowship at the UCSF Spine Center.",
        "photo": "ping-yeh-chiu.jpg",
        "pubs": True,
    },
    {
        "id": "yeh",
        "zh": "葉祐成",
        "en": "Yu-Cheng Yeh, MD",
        "title_zh": "主治醫師、助理教授",
        "title_en": "Attending Physician; Assistant Professor",
        "spec_zh": [
            "微創俯臥側方融合（prone lateral OLIF）、單通道與雙通道脊椎內視鏡手術",
            "兒童脊椎側彎與成人脊椎畸形矯正",
            "脊椎腫瘤手術（全椎體整塊切除、跨專科團隊治療）",
            "頸椎與腰椎人工椎間盤置換、頸椎與上頸椎（C0–C2）手術",
            "後縱韌帶骨化、黃韌帶鈣化等複雜脊椎手術",
            "骨質疏鬆脊椎骨折、退化性脊椎疾病、脊椎翻修、感染與外傷手術",
        ],
        "spec_en": [
            "Minimally invasive prone lateral OLIF; uniportal and biportal endoscopic spine surgery",
            "Pediatric scoliosis and adult spinal deformity correction",
            "Spinal tumor surgery (total en bloc spondylectomy, multidisciplinary treatment)",
            "Cervical and lumbar artificial disc replacement; cervical and upper cervical (C0–C2) spine surgery",
            "Complex spine surgery, including OPLL and calcification of the ligamentum flavum",
            "Osteoporotic vertebral fractures, degenerative spinal disorders, revision surgery, spinal infections and spinal trauma",
        ],
        "bio_zh": "現任長庚醫院助理教授、骨科部脊椎科主治醫師。台灣大學醫學系畢業。曾於台大醫院脊椎腫瘤中心擔任研究員，並赴日本及中國多家醫院進修。",
        "bio_en": "Assistant Professor at Chang Gung Hospital and attending physician in the Spine Division. He graduated from National Taiwan University College of Medicine and was a research fellow at the Spinal Tumor Center of National Taiwan University Hospital. He has also received further training at several hospitals in Japan and China.",
        "photo": "yu-cheng-yeh.jpg",
    },
    {
        "id": "hu",
        "zh": "胡永學",
        "en": "Yung-Hsueh Hu, MD",
        "title_zh": "主治醫師、助理教授",
        "title_en": "Attending Physician; Assistant Professor",
        "spec_zh": [
            "脊椎微創內視鏡手術",
            "微創脊椎融合手術",
            "脊椎腫瘤治療",
            "脊椎外傷手術",
            "脊椎翻修手術",
        ],
        "spec_en": [
            "Minimally invasive endoscopic spine surgery",
            "Minimally invasive fusion",
            "Spinal tumor surgery",
            "Spinal trauma",
            "Revision spine surgery",
        ],
        "bio_zh": "現任長庚醫院助理教授、林口長庚主治醫師。台灣大學醫學系畢業。曾任林口長庚骨科研修醫師及骨科住院醫師。",
        "bio_en": "Assistant Professor at Chang Gung Hospital and attending physician at Linkou Chang Gung. He graduated from National Taiwan University College of Medicine and trained as an orthopaedic fellow and resident at Linkou Chang Gung.",
        "photo": "yung-hsueh-hu.jpg",
    },
    {
        "id": "luo",
        "zh": "羅安志",
        "en": "An-Jhih Luo, MD",
        "title_zh": "主治醫師、講師",
        "title_en": "Attending Physician; Lecturer",
        "spec_zh": ["脊椎外科"],
        "spec_en": ["Spine surgery"],
        "spec_tbd": True,
        "bio_zh": "現任長庚醫院講師、林口長庚主治醫師。高雄醫學大學醫學系畢業。曾任骨科部脊椎科研修醫師及林口長庚骨科住院醫師。",
        "bio_en": "Lecturer at Chang Gung Hospital and attending physician at Linkou Chang Gung. He graduated from Kaohsiung Medical University and trained as a Spine Division fellow and as an orthopaedic resident at Linkou Chang Gung.",
        "photo": None,
    },
    {
        "id": "chen-wc",
        "zh": "陳韋誠",
        "en": "Wei-Cheng Chen, MD",
        "title_zh": "主治醫師",
        "title_en": "Attending Physician",
        "spec_zh": ["脊椎外科"],
        "spec_en": ["Spine surgery"],
        "spec_tbd": True,
        "bio_zh": "陽明交通大學醫學系畢業，現任林口長庚紀念醫院骨科部脊椎科主治醫師。",
        "bio_en": "Attending physician in the Spine Division, Department of Orthopaedic Surgery, Linkou Chang Gung Memorial Hospital. He graduated from National Yang Ming Chiao Tung University School of Medicine.",
        "photo": None,
    },
]

CHIU_PUBS = [
    ("Lin CR, Tsai SHL, Tsai PA, Chen YJ, Chen MH, Tsai SA, Hsu LS, Lee KH, Lee ZY, Kao FC, Hsieh MK, Tsai TT, Lai PL, Fu TS, Niu CC, Chiu PY. What is the best strategy for C3 in open-door laminoplasty: laminectomy versus laminoplasty—a systematic review and meta-analysis. The Spine Journal. 2025;25(7):1440-1454.",
     "10.1016/j.spinee.2025.01.034", "通訊作者", "Corresponding author"),
    ("Chiu PY, Choy W, Mazur-Hart DJ, Lau D, Kim J, Nguyen TH, Clark AJ, Deviren V, Ames CP. A retrospective analysis of 513 patients undergoing pedicle subtraction osteotomy for adult spinal deformity by a single surgical team: are elderly patients at an elevated risk for complications? Journal of Neurosurgery: Spine. 2024;41(5):666-675.",
     "10.3171/2024.5.SPINE24105", "第一作者", "First author"),
    ("Chien YS, Chang CY, Chiu PY, Chen CF. Hand-powered micro-slit-gated microfluidics for concurrent blood typing and hematocrit estimation. Biosensors and Bioelectronics. 2027;315:119215.",
     "10.1016/j.bios.2026.119215", "共同第一作者", "Co-first author"),
    ("Liao YM, Chiu PY, Chien YS, Chen CF. Music Box-Inspired Semi-Automatic Hematocrit Validation Device. ACS Sensors. 2023;8(8):2952-2959.",
     "10.1021/acssensors.3c00129", "共同第一作者", "Co-first author"),
    ("Chen WC, Tsai HI, Kao FC, Tsai TT, Niu CC, Chen LH, Lai PL, Chiu PY. Effects of erector spinae plane block on intraoperative blood pressure variability, blood loss, and postoperative pain in transforaminal lumbar interbody fusion. Scientific Reports. 2025;15:27721.",
     "10.1038/s41598-025-13518-x", "通訊作者", "Corresponding author"),
]



# Representative papers chosen from the division publication list.
# 邱炳燁 keeps the papers he supplied (CHIU_PUBS).
REPRESENTATIVE_IDS = {
    # Re-picked 2027-01-02: verified first (incl. co-first) or corresponding author papers first.
    "fu": [69, 175, 253, 100, 172],
    "lai": [67, 160, 71, 28, 122],
    "tsai": [284, 26, 282, 174, 200],
    "chen-lh": [349, 306, 297, 354, 288],
    "niu": [81, 194, 366, 40, 114],
    "hsieh": [75, 88, 39, 51, 68],
    "kao": [112, 190, 137, 124, 15],
    "hu": [40, 12, 36, 169, 106],
    "yeh": [18, 127, 59, 41, 56],
    "luo": [99, 91, 12, 183, 54],
    "yu": [41, 186, 227, 271, 212],
    "chen-wc": [27, 115, 123, 92, 95],
}


def representative_papers(doc_id: str) -> list:
    ids = REPRESENTATIVE_IDS.get(doc_id, [])
    if not ids:
        return []
    data = json.loads((ROOT / "data" / "publications.json").read_text(encoding="utf-8"))
    by_id = {paper["id"]: paper for paper in data["papers"]}
    return [by_id[i] for i in ids if i in by_id]


def publication_roles() -> dict:
    path = ROOT / "data" / "publication_roles.json"
    return json.loads(path.read_text(encoding="utf-8"))["roles"]


def role_label(role: dict, lang: str) -> str:
    """Format a verified author role. Co-first counts as first; co-corresponding counts as corresponding."""
    first = bool(role.get("first") or role.get("cofirst"))
    corr = bool(role.get("corresponding"))
    if lang == "zh":
        f = "共同第一作者" if role.get("cofirst") else "第一作者"
        if first and corr:
            return f + "、通訊作者"
        if first:
            return f
        if corr:
            return "通訊作者"
        return "共同作者"
    f = "Co-first author" if role.get("cofirst") else "First author"
    if first and corr:
        return f + " and corresponding author"
    if first:
        return f
    if corr:
        return "Corresponding author"
    return "Co-author"


def representative_role(paper: dict, doc_id: str, lang: str) -> str:
    # Roles come from data/publication_roles.json, verified against publisher /
    # PMC records (see publications/corresponding_audit.csv).
    # Note: "*" in authors_marked marks division members, not corresponding authors.
    roles = publication_roles().get(doc_id, {})
    role = roles.get(str(paper["id"]))
    if role is None:
        raise SystemExit(f"no verified role for {doc_id} paper {paper['id']}")
    return role_label(role, lang)


def chiu_role(doi: str, lang: str) -> str:
    data = json.loads((ROOT / "data" / "publications.json").read_text(encoding="utf-8"))
    roles = publication_roles().get("chiu", {})
    for paper in data["papers"]:
        if (paper.get("doi") or "").lower() == doi.lower() and str(paper["id"]) in roles:
            return role_label(roles[str(paper["id"])], lang)
    role = roles.get("doi:" + doi.lower())
    if role is None:
        raise SystemExit(f"no verified role for chiu paper {doi}")
    return role_label(role, lang)


AUTHOR_ABBR = {
    "fu": "Fu TS",
    "lai": "Lai PL",
    "tsai": "Tsai TT",
    "chen-lh": "Chen LH",
    "niu": "Niu CC",
    "hsieh": "Hsieh MK",
    "kao": "Kao FC",
    "chiu": "Chiu PY",
    "hu": "Hu YH",
    "yeh": "Yeh YC",
    "luo": "Luo AJ",
    "yu": "Yu CW",
    "chen-wc": "Chen WC",
}


def representative_list_html(doc: dict, lang: str) -> str:
    if doc.get("pubs"):
        lis = []
        for cite, doi, role_zh, role_en in CHIU_PUBS:
            role = chiu_role(doi, lang)
            lis.append(f'<li><p class="cite">{e(cite)}</p><p class="pub-meta">{e(role)} · <a href="https://doi.org/{e(doi)}">DOI: {e(doi)}</a></p></li>')
        return f'<ul class="pub-list">{"".join(lis)}</ul>'
    papers = representative_papers(doc["id"])
    if not papers:
        return ""
    lis = []
    abbr = AUTHOR_ABBR[doc["id"]]
    for paper in papers:
        authors = publication_authors_html(paper["authors_marked"])
        cite = f'{authors}. {e(paper["title"])}. {e(publication_citation(paper))}'
        role = representative_role(paper, doc["id"], lang)
        links = []
        if paper.get("doi"):
            links.append(f'<a href="https://doi.org/{e(paper["doi"])}">DOI: {e(paper["doi"])}</a>')
        if paper.get("pmid"):
            links.append(f'<a href="https://pubmed.ncbi.nlm.nih.gov/{e(str(paper["pmid"]))}/">PMID: {e(str(paper["pmid"]))}</a>')
        meta = e(role)
        if links:
            meta += " · " + " · ".join(links)
        lis.append(f'<li><p class="cite">{cite}</p><p class="pub-meta">{meta}</p></li>')
    return f'<ul class="pub-list">{"".join(lis)}</ul>'


def e(text: str) -> str:
    return html.escape(text, quote=True)


def email_link() -> str:
    # HTML entities keep the address readable and clickable, while hiding the raw string from simple scrapers.
    return '<a class="email" href="mailto:cgmhorthospine&#64;gmail.com">cgmhorthospine&#64;gmail.com</a>'


def prefix_for(path: str) -> str:
    depth = path.count("/")
    return "../" * depth


def page_href(prefix: str, lang: str, slug: str) -> str:
    if lang == "en":
        return f"{prefix}en/{slug}" if slug else f"{prefix}en/"
    return f"{prefix}{slug}" if slug else (prefix or "./")


def other_href(prefix: str, lang: str, slug: str) -> str:
    if lang == "zh":
        if slug.startswith("primer/"):
            return f"{prefix}en/"
        return f"{prefix}en/{slug}" if slug else f"{prefix}en/"
    return f"{prefix}{slug}" if slug else prefix or "./"


def write_en_redirect(folder: str, target: str, label: str) -> None:
    dest = ROOT / folder / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(f"""<!DOCTYPE html>
<html lang="en">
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


def layout(lang: str, slug: str, title: str, description: str, body: str, current: str, noindex: bool = False) -> str:
    path = ("en/" if lang == "en" else "") + slug
    if slug and not slug.endswith("/"):
        path += "/"
    if slug == "":
        path = "en/" if lang == "en" else ""
    prefix = prefix_for(path if path else "")
    # home zh path "" -> prefix ""
    if lang == "zh" and slug == "":
        prefix = ""
    elif lang == "en" and slug == "":
        prefix = "../"
    else:
        prefix = prefix_for(("en/" if lang == "en" else "") + slug)

    html_lang = "zh-Hant" if lang == "zh" else "en"
    brand_kicker = "林口長庚紀念醫院 骨科部" if lang == "zh" else "Linkou Chang Gung Memorial Hospital"
    brand_name = "脊椎科" if lang == "zh" else "Spine Division"
    skip = "跳到主要內容" if lang == "zh" else "Skip to content"
    menu = "選單" if lang == "zh" else "Menu"
    home = page_href(prefix, lang, "")
    nav_items = []
    for item_slug, zh, en in NAV:
        label = zh if lang == "zh" else en
        if lang == "en" and item_slug == "primer/":
            href = page_href(prefix, "zh", item_slug)
        elif lang == "zh" and item_slug == "fellowship/":
            href = page_href(prefix, "en", item_slug)
        else:
            href = page_href(prefix, lang, item_slug)
        current_attr = ' aria-current="page"' if item_slug == current else ""
        nav_items.append(f'<a href="{href}"{current_attr}>{e(label)}</a>')
    zh_href = other_href(prefix, "en", slug) if lang == "en" else None
    if lang == "en" and slug == "fellowship/":
        zh_href = prefix or "./"  # fellowship is English-only (Tim 2027-01-02)
    en_href = other_href(prefix, "zh", slug) if lang == "zh" else None
    globe = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="10"></circle><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"></path></svg>'
    if lang == "zh":
        lang_html = f'<div class="lang"><a href="{en_href}" hreflang="en" lang="en">{globe}<span>English</span></a></div>'
    else:
        lang_html = f'<div class="lang"><a href="{zh_href}" hreflang="zh-Hant" lang="zh-Hant">{globe}<span>中文</span></a></div>'

    footer_org = (
        "林口長庚紀念醫院　骨科部　脊椎科"
        if lang == "zh"
        else "Spine Division, Department of Orthopaedic Surgery, Linkou Chang Gung Memorial Hospital"
    )
    footer_email = (
        f"聯絡信箱：{email_link()}"
        if lang == "zh"
        else f"Email: {email_link()}"
    )
    extra_scripts = f'  <script src="{prefix}js/publications.js"></script>\n' if slug == "research/" else ""
    addr = (
        "桃園市龜山區復興街5號"
        if lang == "zh"
        else "No. 5, Fuxing Street, Guishan District, Taoyuan City, Taiwan"
    )
    zh_home = prefix or "./"
    en_home = f"{prefix}en/"
    alt_zh = f"{prefix}{slug}" if (slug and slug != "fellowship/") else zh_home
    alt_en = en_home if (not slug or slug.startswith("primer/")) else f"{prefix}en/{slug}"

    footer_gallery = "\n"
    if slug.startswith("primer/") and slug != "primer/":
        gallery_href = prefix + ("en/" if lang == "en" else "") + "gallery/"
        gallery_label = "活動剪影" if lang == "zh" else "Gallery"
        footer_gallery += f'        <p><a href="{gallery_href}">{gallery_label}</a></p>\n'
    css_version = "?v=20270102-featured-merged"
    robots_meta = '\n  <meta name="robots" content="noindex">' if noindex else ""
    return f"""<!DOCTYPE html>
<html lang="{html_lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(description)}">{robots_meta}
  <link rel="icon" href="{prefix}favicon.ico" sizes="any">
  <link rel="icon" href="{prefix}favicon-32.png" type="image/png" sizes="32x32">
  <link rel="icon" href="{prefix}favicon-16.png" type="image/png" sizes="16x16">
  <link rel="apple-touch-icon" href="{prefix}apple-touch-icon.png">
  <link rel="stylesheet" href="{prefix}css/site.css{css_version}">
  <link rel="alternate" hreflang="zh-Hant" href="{alt_zh}">
  <link rel="alternate" hreflang="en" href="{alt_en}">
</head>
<body>
  <a class="skip" href="#content">{skip}</a>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="brand" href="{home}">
        <img src="{prefix}images/logo.png" alt="" width="52" height="52">
        <span class="brand-text">
          <span class="brand-kicker">{e(brand_kicker)}</span>
          <span class="brand-name">{e(brand_name)}</span>
        </span>
      </a>
      {lang_html}
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">{menu}</button>
      <nav class="site-nav" id="site-nav" aria-label="{'主要導覽' if lang == 'zh' else 'Primary'}">
        {''.join(nav_items)}
      </nav>
    </div>
  </header>
  {body}
  <footer class="site-footer">
    <div class="wrap footer-grid">
      <div>
        <p>{e(footer_org)}</p>
        <p>{e(addr)}</p>
        <p>{footer_email}</p>{footer_gallery}      </div>
    </div>
  </footer>
  <script src="{prefix}js/site.js"></script>
{extra_scripts}</body>
</html>
"""


def write_page(lang: str, slug: str, title: str, description: str, body: str, current: str, noindex: bool = False) -> None:
    rel = (("en/" if lang == "en" else "") + slug + "index.html") if slug else (("en/index.html") if lang == "en" else "index.html")
    dest = ROOT / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(layout(lang, slug, title, description, body, current, noindex=noindex), encoding="utf-8")
    print("wrote", rel)


def credit_campus(lang: str) -> str:
    if lang == "zh":
        return "院區照片：Foxy1219，CC BY-SA 4.0。原始檔案經裁切與壓縮。"
    return "Campus photograph: Foxy1219, CC BY-SA 4.0. Cropped and compressed from the original."


def home(lang: str) -> str:
    p = "" if lang == "zh" else "../"
    if lang == "zh":
        body = f"""
  <section class="hero">
    <div class="wrap hero-grid">
      <div class="hero-copy">
        <p class="eyebrow">林口長庚紀念醫院　骨科部</p>
        <h1>脊椎科</h1>
        <p>我們的團隊照護頸椎、胸椎與腰椎疾病，從常見的退化性疾病，到需要畸形矯正、重建或再次手術的複雜脊椎問題。</p>
      </div>
      <div class="hero-photo">
        <img src="{p}images/campus-lake.jpg" alt="林口長庚紀念醫院院區外觀">
        <p class="hero-credit">照片：Imccgmh／Wikimedia Commons，CC BY-SA 4.0</p>
      </div>
    </div>
  </section>
  <main id="content">
    <div class="wrap">
      <div class="stats">
        <div class="stat stat-highlight"><strong>全台灣最大脊椎專科團隊</strong><span>提供全方面的脊椎治療</span></div>
        <div class="stat stat-highlight"><strong>全台灣最大脊椎手術量能</strong><span>2016–2025 年手術與處置登錄筆數 26,313</span></div>
      </div>
      <section class="section" style="margin-top:48px">
        <h2>關於本科</h2>
        <p class="lede">本科以脊椎畸形矯正及微創脊椎手術為主要特色。團隊依症狀、神經受壓位置、脊椎穩定度及整體排列，評估保守治療與手術的適用時機。</p>
        <div class="feature-grid">
          <a class="feature feature-link" href="about/"><h3>關於脊椎科</h3><p>本科簡介、照護範圍與骨骼關節研究中心。</p></a>
          <a class="feature feature-link" href="team/"><h3>醫師團隊</h3><p>本科十三位醫師的職稱、專長與經歷。</p></a>
          <a class="feature feature-link" href="featured/"><h3>特色手術</h3><p>微創融合、內視鏡、胸椎清創減壓、脊椎感染、頸椎、側彎與駝背矯正、重建及翻修手術。</p></a>
          <a class="feature feature-link" href="research/"><h3>研究與論文</h3><p>各醫師代表論文，以及依主題分類的本科論文。</p></a>
          <a class="feature feature-link" href="en/fellowship/"><h3>研修與訪問</h3><p>國外醫師申請觀察學習與臨床研修（英文頁）。</p></a>
          <a class="feature feature-link" href="fellowship/past/"><h3>歷年來訪</h3><p>歷年國外訪問醫師與學術交流紀錄。</p></a>
          <a class="feature feature-link" href="gallery/"><h3>活動剪影</h3><p>國際交流與學術活動照片。</p></a>
          <a class="feature feature-link" href="patients/"><h3>病人專區</h3><p>就醫準備、醫病共同決策、需要儘快就醫的警訊與網路掛號。</p></a>
          <a class="feature feature-link" href="primer/"><h3>脊椎專書</h3><p>《長庚脊椎入門圖解》，給醫學生與住院醫師的脊椎入門專書。</p></a>
          <a class="feature feature-link" href="contact/"><h3>聯絡與掛號</h3><p>院區地址、機場捷運交通、骨科病房位置與掛號。</p></a>
        </div>
      </section>
    </div>
  </main>
"""
        return body
    body = f"""
  <section class="hero">
    <div class="wrap hero-grid">
      <div class="hero-copy">
        <p class="eyebrow">Department of Orthopaedic Surgery</p>
        <h1>Spine Division</h1>
        <p>Our team cares for disorders of the cervical, thoracic and lumbar spine, from common degenerative conditions to complex problems that require deformity correction, reconstruction or revision surgery.</p>
      </div>
      <div class="hero-photo">
        <img src="{p}images/campus-lake.jpg" alt="Exterior of Linkou Chang Gung Memorial Hospital">
        <p class="hero-credit">Photo: Imccgmh / Wikimedia Commons, CC BY-SA 4.0</p>
      </div>
    </div>
  </section>
  <main id="content">
    <div class="wrap">
      <div class="stats">
        <div class="stat stat-highlight"><strong>Taiwan's largest dedicated spine team</strong><span>Providing comprehensive spine care</span></div>
        <div class="stat stat-highlight"><strong>Taiwan's largest spine surgical volume</strong><span>26,313 surgeries and procedures recorded, 2016–2025</span></div>
      </div>
      <section class="section" style="margin-top:48px">
        <h2>About the division</h2>
        <p class="lede">The division’s main areas of focus are spinal deformity correction and minimally invasive spine surgery. We consider symptoms, the site of nerve compression, spinal stability and overall alignment when deciding between non-operative care and surgery.</p>
        <div class="feature-grid">
          <a class="feature feature-link" href="about/"><h3>About</h3><p>Overview of the division, scope of care and the Bone and Joint Research Center.</p></a>
          <a class="feature feature-link" href="team/"><h3>Team</h3><p>Titles, specialties and experience of the division’s thirteen physicians.</p></a>
          <a class="feature feature-link" href="featured/"><h3>Featured Procedures</h3><p>Minimally invasive fusion, endoscopy, thoracic debridement and decompression, spinal infection, cervical surgery, scoliosis and kyphosis correction, reconstruction and revision surgery.</p></a>
          <a class="feature feature-link" href="research/"><h3>Research</h3><p>Representative papers of each physician and the division’s publications by topic.</p></a>
          <a class="feature feature-link" href="fellowship/"><h3>Fellowship</h3><p>Observership and clinical fellowship applications for physicians from other countries.</p></a>
          <a class="feature feature-link" href="fellowship/past/"><h3>Past Visitors</h3><p>Visiting physicians and academic exchanges over the years.</p></a>
          <a class="feature feature-link" href="gallery/"><h3>Gallery</h3><p>Photographs of international exchange and academic events.</p></a>
          <a class="feature feature-link" href="patients/"><h3>For Patients</h3><p>Preparing for your visit, shared decision-making, warning signs that need prompt care, and online registration.</p></a>
          <a class="feature feature-link" href="../primer/"><h3>Spine Primer (Chinese)</h3><p>Chang Gung Spine Primer, an introductory textbook for medical students and residents, written in Chinese with English terms.</p></a>
          <a class="feature feature-link" href="contact/"><h3>Contact</h3><p>Campus address, getting here by Airport MRT, orthopaedic ward locations and appointments.</p></a>
        </div>
      </section>
    </div>
  </main>
"""
    return body


def about(lang: str) -> str:
    p = "../" if lang == "zh" else "../../"
    if lang == "zh":
        return f"""
  <section class="page-hero"><div class="wrap"><p class="eyebrow">關於脊椎科</p><h1>團隊、醫院與照護範圍</h1><p>林口長庚脊椎科是台灣複雜脊椎疾病的轉診中心。我們同時進行臨床診療、研究與醫師訓練。</p></div></section>
  <main id="content"><div class="wrap">
    <section class="section split">
      <div>
        <h2>我們的團隊</h2>
        <ul class="feature-points">
          <li>本科診治頸椎、胸椎及腰椎疾病。</li>
          <li>本科以脊椎畸形矯正與微創脊椎手術為主要特色。</li>
          <li>手術項目包括微創融合、脊椎內視鏡手術、脊椎畸形矯正，以及脊椎腫瘤與感染手術。</li>
        </ul>
      </div>
      <figure class="figure">
        <img src="{p}images/campus.jpg" alt="林口長庚紀念醫院院區外觀">
        <figcaption class="photo-credit">{credit_campus("zh")}</figcaption>
      </figure>
    </section>
    <section class="section">
      <h2>手術與處置登錄</h2>
      <p>2016 至 2025 年，共登錄 26,313 筆手術與處置。</p>
      <div class="table-wrap"><table>
        <thead><tr><th>登錄診斷</th><th>十年登錄筆數</th></tr></thead>
        <tbody>
          <tr><td>椎管狹窄</td><td>11,934</td></tr>
          <tr><td>退化性脊椎滑脫</td><td>7,586</td></tr>
          <tr><td>骨質疏鬆性椎體壓迫骨折</td><td>6,375</td></tr>
          <tr><td>腰椎椎間盤突出</td><td>5,894</td></tr>
          <tr><td>脊椎感染（化膿性脊椎炎或脊椎結核）</td><td>1,034</td></tr>
          <tr><td>脊椎腫瘤（原發或轉移）</td><td>550</td></tr>
        </tbody>
      </table></div>
      <p class="muted">其他常見診斷包括椎間盤退化、退化性腰椎側彎及脊椎節段性不穩。</p>
    </section>
    <section class="section">
      <h2>林口院區與骨科部</h2>
      <p>林口長庚位於桃園市龜山區，鄰近機場捷運 A8 長庚醫院站。依院方 2024 年簡介，院區有近 3,500 張病床、38 個專科治療中心。骨科主要病房位於復健大樓：七樓為 7H、7G，六樓為 6H、6G。</p>
      <div class="cards-2">
        <article class="panel panel-highlight"><h3>脊椎科</h3><p>從頸腰椎退化、椎管狹窄到複雜畸形、外傷與腫瘤，提供全方面的治療。</p></article>
        <article class="panel"><h3>關節重建科</h3><p>以髖、膝人工關節置換及翻修為主，也處理人工關節感染。</p></article>
        <article class="panel"><h3>運動醫學骨科</h3><p>以關節鏡與關節保留手術治療運動傷害。</p></article>
        <article class="panel"><h3>外傷骨科與小兒骨科</h3><p>處理複雜骨折，以及兒童骨折、先天疾患與脊椎側彎等問題。</p></article>
      </div>
    </section>
    <section class="section panel research-center">
      <h2>骨骼關節研究中心</h2>
      <p>林口長庚骨骼關節研究中心成立於 2015 年，研究領域包括骨與關節感染、骨科生物材料與生物力學、高壓氧醫學，以及可降解藥物釋放植體。中心並推動人工智慧與再生醫學在骨科的應用。</p>
    </section>
  </div></main>
"""
    return f"""
  <section class="page-hero"><div class="wrap"><p class="eyebrow">About the Division</p><h1>Team, hospital and scope of care</h1><p>The Spine Division at Linkou Chang Gung Memorial Hospital is a referral center in Taiwan for complex spinal disorders. Our work combines clinical care, research and physician training.</p></div></section>
  <main id="content"><div class="wrap">
    <section class="section split">
      <div>
        <h2>Our team</h2>
        <ul class="feature-points">
          <li>The division treats disorders of the cervical, thoracic and lumbar spine.</li>
          <li>Our main areas of focus are spinal deformity correction and minimally invasive spine surgery.</li>
          <li>Procedures include minimally invasive fusion, endoscopic spine surgery, spinal deformity correction, and surgery for spinal tumors and infections.</li>
        </ul>
      </div>
      <figure class="figure">
        <img src="{p}images/campus.jpg" alt="Exterior of Linkou Chang Gung Memorial Hospital">
        <figcaption class="photo-credit">{credit_campus("en")}</figcaption>
      </figure>
    </section>
    <section class="section">
      <h2>Surgical and procedural records</h2>
      <p>From 2016 through 2025, the division recorded 26,313 surgical and procedural entries.</p>
      <div class="table-wrap"><table>
        <thead><tr><th>Recorded diagnosis</th><th>Entries over 10 years</th></tr></thead>
        <tbody>
          <tr><td>Spinal stenosis</td><td>11,934</td></tr>
          <tr><td>Degenerative spondylolisthesis</td><td>7,586</td></tr>
          <tr><td>Osteoporotic vertebral compression fracture</td><td>6,375</td></tr>
          <tr><td>Lumbar disc herniation</td><td>5,894</td></tr>
          <tr><td>Spinal infections (pyogenic or tuberculous)</td><td>1,034</td></tr>
          <tr><td>Spinal tumors (primary or metastatic)</td><td>550</td></tr>
        </tbody>
      </table></div>
      <p class="muted">Other frequently recorded conditions include degenerative disc disease, degenerative lumbar scoliosis and segmental instability.</p>
    </section>
    <section class="section">
      <h2>The hospital and department</h2>
      <p>The Linkou campus is in Guishan, Taoyuan, beside Chang Gung Memorial Hospital Station (A8) on the Airport MRT. The hospital’s 2024 profile reported nearly 3,500 beds and 38 specialist treatment centers. The main orthopaedic wards are in the Rehabilitation Building: 7H and 7G on the seventh floor, and 6H and 6G on the sixth floor.</p>
      <div class="cards-2">
        <article class="panel panel-highlight"><h3>Spine Division</h3><p>For cervical and lumbar degenerative disease and spinal stenosis, as well as complex deformity, trauma and tumors, we provide comprehensive treatment.</p></article>
        <article class="panel"><h3>Joint Reconstruction</h3><p>Primary and revision hip and knee replacement, including treatment of periprosthetic joint infection.</p></article>
        <article class="panel"><h3>Sports Medicine</h3><p>Arthroscopic and joint-preserving treatment for sports injuries.</p></article>
        <article class="panel"><h3>Trauma and Pediatric Orthopaedics</h3><p>Fixation and reconstruction for complex fractures, and care for children’s fractures, congenital disorders and scoliosis.</p></article>
      </div>
    </section>
    <section class="section panel research-center">
      <h2>Bone and Joint Research Center</h2>
      <p>Established in 2015, the Bone and Joint Research Center at Linkou Chang Gung Memorial Hospital conducts research on bone and joint infections, orthopaedic biomaterials and biomechanics, hyperbaric oxygen medicine, and biodegradable drug-delivery implants. The center also develops orthopaedic applications of artificial intelligence and regenerative medicine.</p>
    </section>
  </div></main>
"""


def team(lang: str) -> str:
    p = "../" if lang == "zh" else "../../"
    cards = []
    for doc in DOCTORS:
        photo = doc["photo"]
        src = f"{p}images/portraits/{photo}" if photo else f"{p}images/portraits/doctor-icon.svg"
        alt = (f"{doc['zh']}醫師" if lang == "zh" else doc["en"]) if photo else ""
        name = doc["zh"] if lang == "zh" else doc["en"]
        sub = doc["en"] if lang == "zh" else ""
        title = doc["title_zh"] if lang == "zh" else doc["title_en"]
        specs = doc["spec_zh"] if lang == "zh" else doc["spec_en"]
        bio = doc["bio_zh"] if lang == "zh" else doc["bio_en"]
        spec_html = "".join(f"<li>{e(item)}</li>" for item in specs)
        extra = ""
        if doc.get("spec_tbd"):
            extra = ""
        pubs = ""
        photo_note = ""
        if not photo:
            photo_note = ""
        cards.append(f"""
        <article class="doctor" id="{doc['id']}">
          <div class="doctor-photo"><img src="{src}" alt="{e(alt)}"></div>
          <div class="doctor-body">
            <h2>{e(name)}</h2>
{('            <p class="en-name">' + e(sub) + '</p>\n') if sub else ''}            <p class="title">{e(title)}</p>
            <ul>{spec_html}</ul>
            <p class="bio">{e(bio)}</p>
          </div>
        </article>""")
    if lang == "zh":
        intro = "認識本科十三位醫師，了解各醫師的職稱、專長與經歷。"
        h1, eye = "醫師團隊", "醫師團隊"
    else:
        intro = "Meet the division’s thirteen physicians and learn about their titles, specialties and experience."
        h1, eye = "Physician team", "Team"
    return f"""
  <section class="page-hero"><div class="wrap"><p class="eyebrow">{eye}</p><h1>{h1}</h1><p>{e(intro)}</p></div></section>
  <main id="content"><div class="wrap">
    <div class="team-grid">{''.join(cards)}</div>
  </div></main>
"""


def procedures(lang: str) -> str:
    p = "../" if lang == "zh" else "../../"
    if lang == "zh":
        return f"""
  <section class="page-hero"><div class="wrap"><p class="eyebrow">特色手術</p><h1>依病情選擇治療方式</h1><p>本科會向病人及家人說明治療目的、風險與其他選擇，並共同決定治療方式。</p></div></section>
  <main id="content"><div class="wrap">
    <section class="section"><h2>微創腰椎脊椎融合手術</h2>
      {feature_grid("zh", MIS_FEATURES, p)}
      <ul class="feature-points">
        <li>對於椎間盤突出、椎管狹窄或脊椎滑脫，本科會先評估單純減壓是否足夠。</li>
        <li>需要增加脊椎穩定度時，會一併進行融合手術。</li>
        <li>術式包括微創經椎間孔腰椎椎體間融合術（MIS TLIF）與後外側融合術（PLF）。</li>
        <li>適合者可考慮人工椎間盤置換。</li>
      </ul>
    </section>
    <section class="section"><h2>胸椎椎體間清創減壓手術</h2>
      {feature_grid("zh", THORACIC_FEATURES, p)}
    </section>
    <section class="section"><h2>脊椎內視鏡手術</h2>
      {feature_grid("zh", ENDO_FEATURES, p)}
      <ul class="feature-points">
        <li>手術經由小切口，以內視鏡進行神經減壓。</li>
        <li>適用於經評估適合此術式的椎間盤突出或椎管狹窄病人。</li>
      </ul>
    </section>
    <section class="section"><h2>頸椎手術與椎板成形術</h2>
      <ul class="feature-points">
        <li>頸椎脊髓病變可採前路或後路減壓手術。</li>
        <li>多節段病變可考慮椎板成形術，以保留活動度。</li>
        <li>適合保留頸椎活動度的病人，可考慮頸椎人工椎間盤置換。</li>
      </ul>
    </section>
    <section class="section"><h2>脊椎側彎與駝背矯正</h2>
      <ul class="feature-points">
        <li>規劃從站立全脊椎 X 光開始。</li>
        <li>評估正面與側面排列，決定矯正目標與固定範圍。</li>
        <li>治療範圍包括青少年側彎、成人退化性側彎、駝背與矢狀面失衡。</li>
      </ul>
    </section>
    <section class="section"><h2>腫瘤、感染與骨折重建</h2>
      {feature_grid("zh", TUMOUR_FEATURES, p)}
      <ul class="feature-points">
        <li>本科依神經受壓情形、骨質與脊椎穩定度，規劃減壓、清創、固定或重建手術。</li>
        <li>脊椎感染手術以清除感染組織為主，必要時進行固定或融合。</li>
        <li>部分骨質疏鬆性壓迫骨折可考慮椎體成形術。</li>
      </ul>
    </section>
    <section class="section"><h2>翻修手術</h2>
      <p>檢視症狀、既往手術與影像，再決定是否再次手術及重建方式。</p>
    </section>
  </div></main>
"""
    return f"""
  <section class="page-hero"><div class="wrap"><p class="eyebrow">Signature surgeries</p><h1>Treatment chosen for the condition</h1><p>We explain the purpose and risks of treatment, as well as the alternatives, and decide on a course of treatment with patients and their families.</p></div></section>
  <main id="content"><div class="wrap">
    <section class="section"><h2>Minimally Invasive Lumbar Spinal Fusion</h2>
      {feature_grid("en", MIS_FEATURES, p)}
      <ul class="feature-points">
        <li>For disc herniation, spinal stenosis or spondylolisthesis, the division first assesses whether decompression alone is sufficient.</li>
        <li>Fusion is added when the spine needs additional stability.</li>
        <li>Procedures include minimally invasive transforaminal lumbar interbody fusion (MIS TLIF) and posterolateral fusion (PLF).</li>
        <li>Artificial disc replacement is an option for suitable patients.</li>
      </ul>
    </section>
    <section class="section"><h2>Thoracic interbody debridement and decompression</h2>
      {feature_grid("en", THORACIC_FEATURES, p)}
    </section>
    <section class="section"><h2>Endoscopic spine surgery</h2>
      {feature_grid("en", ENDO_FEATURES, p)}
      <ul class="feature-points">
        <li>The procedure uses an endoscope to decompress nerves through a small incision.</li>
        <li>It is used for suitable patients with disc herniation or spinal stenosis.</li>
      </ul>
    </section>
    <section class="section"><h2>Cervical surgery and laminoplasty</h2>
      <ul class="feature-points">
        <li>Cervical myelopathy can be treated with anterior or posterior decompression.</li>
        <li>Multilevel disease may be treated with laminoplasty, which aims to preserve motion.</li>
        <li>Cervical disc arthroplasty is an option when motion preservation is appropriate.</li>
      </ul>
    </section>
    <section class="section"><h2>Scoliosis and kyphosis correction</h2>
      <ul class="feature-points">
        <li>Planning begins with standing whole-spine radiographs.</li>
        <li>Frontal and lateral alignment guide the correction goals and fusion levels.</li>
        <li>The division treats adolescent scoliosis, adult degenerative scoliosis, kyphosis and sagittal imbalance.</li>
      </ul>
    </section>
    <section class="section"><h2>Reconstruction for tumors, infection and fractures</h2>
      {feature_grid("en", TUMOUR_FEATURES, p)}
      <ul class="feature-points">
        <li>Nerve compression, bone quality and stability guide decompression, debridement, fixation or reconstruction.</li>
        <li>Surgery for spinal infection removes infected tissue, with fixation or fusion when needed.</li>
        <li>Vertebroplasty is an option for selected osteoporotic compression fractures.</li>
      </ul>
    </section>
    <section class="section"><h2>Revision surgery</h2>
      <p>Symptoms, earlier operations and imaging are reviewed before deciding on further surgery and reconstruction.</p>
    </section>
  </div></main>
"""


def publication_count() -> int:
    data = json.loads((ROOT / "data" / "publications.json").read_text(encoding="utf-8"))
    return int(data["count"])



PUB_CATEGORIES = [
    ("infection", "脊椎感染、骨關節感染與感染診斷", "Spine & Joint Infection · Infection Diagnostics"),
    ("disc", "椎間盤、軟骨與再生醫學", "Intervertebral Disc, Cartilage & Regenerative Medicine"),
    ("osteo", "骨質疏鬆與骨品質", "Osteoporosis & Bone Quality"),
    ("fracture", "骨折診斷、治療與預後", "Fracture Diagnosis, Treatment & Outcomes"),
    ("biomech", "生物力學、植入物與固定技術", "Biomechanics, Implants & Fixation"),
    ("cervical", "頸椎疾病與脊椎畸形", "Cervical Disorders & Spinal Deformity"),
    ("surgery", "胸腰椎手術與融合技術", "Thoracolumbar Surgery & Fusion Techniques"),
    ("tumor", "脊椎腫瘤", "Spinal Tumors"),
    ("ai", "人工智慧與影像分析", "Artificial Intelligence & Imaging"),
    ("comp", "手術併發症、疼痛與手術全期照護", "Complications, Pain & Perioperative Care"),
    ("bio", "生醫材料與組織工程", "Biomaterials & Tissue Engineering"),
    ("biosensing", "生物感測與檢測平臺", "Biosensing & Diagnostic Platforms"),
    ("other", "其他骨科研究", "Other Orthopaedic Research"),
]


def publication_citation(paper: dict) -> str:
    loc = str(paper["year"])
    if paper.get("volume"):
        loc += ";" + str(paper["volume"])
        if paper.get("issue"):
            loc += "(" + str(paper["issue"]) + ")"
    elif paper.get("issue"):
        loc += ";(" + str(paper["issue"]) + ")"
    if paper.get("pages"):
        loc += ":" + str(paper["pages"])
    return f'{paper["journal"]}. {loc}.'


def publication_authors_html(marked: str) -> str:
    parts = []
    for part in marked.split(";"):
        raw = part.strip()
        member = raw.endswith("*")
        name = raw[:-1] if member else raw
        safe = e(name)
        parts.append(f'<span class="division-author">{safe}</span>' if member else safe)
    return ", ".join(parts)


def publication_link_html(paper: dict) -> str:
    if paper.get("doi"):
        return f'<a href="https://doi.org/{e(paper["doi"])}">DOI</a>'
    return f'<a href="{e(paper["pubmed_url"])}">PubMed</a>'


def publication_categories_html(lang: str) -> str:
    data = json.loads((ROOT / "data" / "publications.json").read_text(encoding="utf-8"))
    assign = json.loads((ROOT / "data" / "publication_categories.json").read_text(encoding="utf-8"))
    papers = data["papers"]
    if len(assign) != len(papers) or len(papers) != int(data["count"]):
        raise SystemExit("publication category map does not cover every paper")
    grouped = {key: [] for key, _, _ in PUB_CATEGORIES}
    for paper in papers:
        key = assign[str(paper["id"])]
        grouped[key].append(paper)
    blocks = []
    ordered = sorted(PUB_CATEGORIES, key=lambda c: -len(grouped[c[0]]))
    for key, zh, en_name in ordered:
        items = grouped[key]
        items = sorted(items, key=lambda paper: (-int(paper["year"]), int(paper["id"])))
        lis = []
        for paper in items:
            hay = " ".join([
                paper["title"], paper["authors"], paper["journal"], str(paper["year"]),
                paper.get("doi") or "", paper.get("pmid") or "",
            ]).lower()
            lis.append(
                f'<li data-year="{paper["year"]}" data-search="{e(hay)}">'
                f'<p class="pub-authors">{publication_authors_html(paper["authors_marked"])}</p>'
                f'<p class="pub-title">{e(paper["title"])}</p>'
                f'<p class="pub-meta">{e(publication_citation(paper))} {publication_link_html(paper)}</p>'
                "</li>"
            )
        count = len(items)
        if lang == "zh":
            summary = (
                f'<span class="pub-cat-zh">{e(zh)}</span>'
                f'<span class="publication-count">（{count}）</span>'
                f'<span class="pub-cat-en" lang="en">{e(en_name)}</span>'
            )
        else:
            summary = (
                f'<span class="pub-cat-zh">{e(en_name)}</span>'
                f'<span class="publication-count">({count})</span>'
            )
        blocks.append(
            f'<details class="publication-category" id="topic-{key}">'
            f"<summary>{summary}</summary>"
            f'<ul class="pub-list">{''.join(lis)}</ul>'
            "</details>"
        )
    return "\n".join(blocks)


def research(lang: str) -> str:
    import hashlib

    body = research_base(lang)
    path = ROOT / "data" / "publication_annotations.json"
    if not path.exists():
        return body
    annotations = json.loads(path.read_text(encoding="utf-8")).get(lang, {})

    def annotate(match):
        item = match.group(0)
        key = hashlib.sha256(item.encode("utf-8")).hexdigest()[:20]
        note = annotations.get(key)
        if not note:
            return item
        if "html" in note:
            return note["html"]
        marker = "</p></li>"
        before, sep, after = item.rpartition(marker)
        return before + f' <span class="journal-if">IF {e(note["if"])}</span>' + sep + after

    return re.sub(r"<li(?: [^>]*)?>.*?</li>", annotate, body, flags=re.S)


def research_base(lang: str) -> str:
    p = "../" if lang == "zh" else "../../"
    total = publication_count()
    cards = []
    for doc in DOCTORS:
        name = doc["zh"] if lang == "zh" else doc["en"]
        listing = representative_list_html(doc, lang)
        if listing:
            cards.append(f'<article class="pub-block"><h3>{e(name)}</h3>{listing}</article>')

    if lang == "zh":
        return f"""
  <section class="page-hero"><div class="wrap"><p class="eyebrow">研究與論文</p><h1>從臨床問題到發表</h1><p>團隊研究涵蓋脊椎畸形與影像分析、微創手術、脊椎固定、感染與腫瘤，以及手術前後照護。</p></div></section>
  <main id="content"><div class="wrap">
    <section class="section">
      <h2>本科論文</h2>
      <p>本科共 {total} 篇論文，依研究主題分類。點選分類可展開完整列表，各分類內由新到舊排列。深藍色標示者為本科成員。</p>
      <p class="if-note">IF（影響係數）：2025 年 Journal Citation Reports</p>
      <div id="pub-app" data-lang="zh">
        <form class="pub-filters" action="#" onsubmit="return false">
          <label>搜尋<input id="pub-search" type="search" placeholder="標題、作者、期刊或 DOI" autocomplete="off"></label>
          <label>年份<select id="pub-year"></select></label>
          <button id="pub-clear" type="button">清除</button>
        </form>
        <div id="pub-list">
{publication_categories_html("zh")}
        </div>
        <p class="pub-empty" id="pub-empty" hidden>沒有符合的論文。</p>
      </div>
    </section>
    <section class="section">
      <h2>各醫師代表論文</h2>
      <div class="cards-2">{''.join(cards)}</div>
    </section>
    <section class="section">
      <h2>研究影像</h2>
      {feature_grid("zh", RESEARCH_FEATURES, p)}
    </section>
    <section class="section">
      <h2>獎項</h2>
      <p>2026 年 12 月 29 日，林口長庚紀念醫院團隊以「萬用脊椎骨釘拔除器」獲得第二十三屆國家新創獎臨床新創獎。團隊成員為蔡宗廷、陳韋誠、何怡蒨、黃芊瑄、王上元。</p>
      <div class="gallery">
        <figure><img src="../images/awards/national-innovation-award-2026-plaque.jpg" alt="第二十三屆國家新創獎獎牌，萬用脊椎骨釘拔除器獲臨床新創獎。" width="792" height="1086" loading="lazy"><figcaption>第二十三屆國家新創獎獎牌。</figcaption></figure>
      </div>
    </section>
  </div></main>
"""
    return f"""
  <section class="page-hero"><div class="wrap"><p class="eyebrow">Research and publications</p><h1>From clinical questions to publication</h1><p>The division’s research includes spinal deformity and imaging, minimally invasive surgery, spinal fixation, infection and tumors, and care before and after surgery.</p></div></section>
  <main id="content"><div class="wrap">
    <section class="section">
      <h2>Division publications</h2>
      <p>The Spine Division has {total} papers, grouped by research topic. Open a category to see the full list. Within each category, papers are arranged from newest to oldest. Division members are highlighted in dark blue.</p>
      <p class="if-note">IF (impact factor): 2025 Journal Citation Reports</p>
      <div id="pub-app" data-lang="en">
        <form class="pub-filters" action="#" onsubmit="return false">
          <label>Search<input id="pub-search" type="search" placeholder="Title, author, journal or DOI" autocomplete="off"></label>
          <label>Year<select id="pub-year"></select></label>
          <button id="pub-clear" type="button">Clear</button>
        </form>
        <div id="pub-list">
{publication_categories_html("en")}
        </div>
        <p class="pub-empty" id="pub-empty" hidden>No matching papers.</p>
      </div>
    </section>
    <section class="section">
      <h2>Representative publications by physician</h2>
      <div class="cards-2">{''.join(cards)}</div>
    </section>
    <section class="section">
      <h2>Research images</h2>
      {feature_grid("en", RESEARCH_FEATURES, p)}
    </section>
    <section class="section">
      <h2>Awards</h2>
      <p>On 29 December 2026, a team from Linkou Chang Gung Memorial Hospital received the 23rd National Innovation Award in the Clinical Research Category for the Universal Pedicle Screw Removal Instrument. The team members are Tsung-Ting Tsai, Wei-Cheng Chen, Yi-Ju Ho, Amy Huang and Sam Wang.</p>
      <div class="gallery">
        <figure><img src="../../images/awards/national-innovation-award-2026-plaque.jpg" alt="Plaque of the 23rd National Innovation Award for the Universal Pedicle Screw Removal Instrument." width="792" height="1086" loading="lazy"><figcaption>Plaque of the 23rd National Innovation Award.</figcaption></figure>
      </div>
    </section>
  </div></main>
"""


def fellowship(lang: str) -> str:
    p = "../" if lang == "zh" else "../../"
    past = f"{p}fellowship/past/" if lang == "zh" else f"{p}en/fellowship/past/"
    if lang == "zh":
        return f"""
  <section class="page-hero"><div class="wrap"><p class="eyebrow">研修與訪問醫師</p><h1>觀察學習與臨床研修</h1><p>林口長庚脊椎科接待國外醫師來院觀摩手術、參加學術會議及短期臨床訓練。</p></div></section>
  <main id="content"><div class="wrap">
    <section class="section">
      <h2>申請前請先聯絡本科</h2>
      <p>請提供履歷、服務醫院與目前職位、預計起訖日期，以及一至兩項學習目標。本科確認可以接待後，正式申請由骨科部秘書辦理。</p>
      <p>訪問醫師聯絡信箱：{email_link()}</p>
    </section>
    <section class="section cards-2">
      <article class="panel"><h3>觀察學習</h3><p>三個月以內。請至少於開始前兩個月提交完整申請。經醫院核准後，可在手術室觀察，但不刷手上台，也不執行臨床處置。</p></article>
      <article class="panel"><h3>臨床研修</h3><p>超過三個月。請至少於開始前四個月提交完整申請。在適當情況下，研修醫師可依核准的訓練計畫，於直接監督下刷手觀察。</p></article>
    </section>
    <section class="section">
      <h2>費用與助手安排</h2>
      <p>本科不收取訓練費用，也不提供薪津或獎學金。訪問期間沒有固定上限，請告知希望的日期，由接待團隊確認醫院可安排的時段。手術團隊選擇第一助手時，會優先安排本院住院醫師及全職臨床研修醫師。</p>
    </section>
    <section class="section">
      <h2>申請步驟</h2>
      <ol class="steps">
        <li>向脊椎科提供履歷、職位、預計起訖日期與學習目標。請寄至 {email_link()}。</li>
        <li>本科確認接待後，透過骨科部秘書提出正式申請。文件須以英文準備，共 12 項。</li>
        <li>醫院正式核准後，可向本科申請邀請函。簽證與交通由申請人自行安排。</li>
      </ol>
    </section>
    <section class="section">
      <h2>正式申請文件</h2>
      <ol>
        <li>護照影本</li>
        <li>證件照片</li>
        <li>英文學位證書</li>
        <li>醫師證書或執照</li>
        <li>骨科專科執照</li>
        <li>六個月內由服務醫院開立、載明一年以上工作經驗的在職證明</li>
        <li>服務醫院推薦信，使用有日期的信頭紙並由推薦人簽署</li>
        <li>已簽署的保密與個人資料同意書（第 14 版），日期在六個月內</li>
        <li>履歷，身分資料須與護照及申請表一致</li>
        <li>骨科醫事人員訓練申請表</li>
        <li>英文健康報告，供長庚家庭醫學科審閱</li>
        <li>旅遊與醫療保險證明</li>
      </ol>
      <p>請下載以下英文版正式申請文件。</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="{p}files/1-1-orthopaedic-training-application.doc" download>下載申請表（英文）</a>
        <a class="btn btn-primary" href="{p}files/1-2-orthopaedic-application-checklist.doc" download>下載申請文件檢核表（英文）</a>
        <a class="btn btn-primary" href="{p}files/2-non-disclosure-agreement-ed14.docx" download>下載保密同意書第 14 版（英文）</a>
        <a class="btn btn-primary" href="{p}files/3-health-report-checklist-v4.docx" download>下載健康報告檢查項目表（英文）</a>
      </div>
    </section>
    <section class="section split">
      <div>
        <h2>交通與住宿</h2>
        <p>林口長庚紀念醫院，桃園市龜山區復興街 5 號。從桃園機場搭乘機場捷運至 A8 長庚醫院站，約 16–21 分鐘。</p>
        <p>訪問醫師可申請免費四人宿舍床位，是否提供由醫院確認。報到地點為綜合大樓 B 棟一樓接待處，桃園市龜山區文化二路 11-5 號。接待時間為每日 08:00–21:00，鑰匙請於 09:00–17:00 領取。短期停留也可自費入住與 A8 站相連的<a href="https://www.google.com/maps/search/?api=1&amp;query=%E7%A6%8F%E5%AE%B9%E5%A4%A7%E9%A3%AF%E5%BA%97+%E6%A1%83%E5%9C%92%E6%A9%9F%E5%A0%B4%E6%8D%B7%E9%81%8BA8">福容大飯店</a>（Google Maps）。</p>
      </div>
      <div>
        <figure class="figure"><img src="{p}images/campus-map.jpg" alt="林口院區英文示意地圖"><figcaption>林口院區示意圖（英文標示）。</figcaption></figure>
        <figure class="figure" style="margin-top:16px"><img src="{p}images/dormitory.jpg" alt="醫院宿舍內部"><figcaption>醫院宿舍內部。</figcaption></figure>
      </div>
    </section>
  </div></main>
"""
    return f"""
  <section class="page-hero"><div class="wrap"><p class="eyebrow">Fellowship and visiting physicians</p><h1>Observership and clinical fellowship</h1><p>The Spine Division hosts physicians from other countries for surgical observation, academic meetings and short-term clinical training.</p></div></section>
  <main id="content"><div class="wrap">
    <section class="section">
      <h2>Contact the division before applying</h2>
      <p>Please provide your CV, hospital and current position, proposed start and end dates, and one or two learning goals. Once the division confirms that it can host you, the formal application is handled by the secretary of the Department of Orthopaedic Surgery.</p>
      <p>Visiting-physician email: {email_link()}</p>
    </section>
    <section class="section cards-2">
      <article class="panel"><h3>Observership</h3><p>Up to and including 3 months. Submit the complete application at least 2 months before the start date. After hospital approval, observers may watch in the operating room but do not scrub in or perform clinical procedures.</p></article>
      <article class="panel"><h3>Clinical fellowship</h3><p>Longer than 3 months. Submit the complete application at least 4 months before the start date. When appropriate, fellows may scrub in to observe under direct supervision, within the approved training plan.</p></article>
    </section>
    <section class="section">
      <h2>Fees and assisting in surgery</h2>
      <p>The Spine Division charges no training fee and offers no stipend or scholarship. There is no fixed limit on the length of a visit. Please state your preferred dates; the host team will confirm what the hospital can accommodate. Residents and full-time clinical fellows have priority when the surgical team selects a first assistant.</p>
    </section>
    <section class="section">
      <h2>How to apply</h2>
      <ol class="steps">
        <li>Send the Spine Division your CV, position, dates and learning goals at {email_link()}.</li>
        <li>After the division confirms the visit, submit the formal application through the department secretary. Prepare all 12 documents in English.</li>
        <li>After formal hospital approval, you may request an invitation letter. Visa and travel arrangements are your responsibility.</li>
      </ol>
    </section>
    <section class="section">
      <h2>Documents for the formal application</h2>
      <ol>
        <li>Copy of passport</li>
        <li>Passport-size photograph</li>
        <li>Degree certificate or diploma in English</li>
        <li>Medical registration or license</li>
        <li>Orthopaedic specialist license</li>
        <li>Employment certificate issued within the last six months, documenting more than one year of work experience</li>
        <li>Recommendation from the employing hospital, on dated letterhead and signed by the referee</li>
        <li>Signed confidentiality and personal data agreement, edition 14, dated within the last six months</li>
        <li>CV with identifying details matching the passport and application</li>
        <li>Completed orthopaedic medical staff training application form</li>
        <li>Health report in English, for review by CGMH Family Medicine</li>
        <li>Proof of travel and medical insurance</li>
      </ol>
      <p>Download the official application documents below.</p>
      <div class="btn-row">
        <a class="btn btn-primary" href="{p}files/1-1-orthopaedic-training-application.doc" download>Download application form</a>
        <a class="btn btn-primary" href="{p}files/1-2-orthopaedic-application-checklist.doc" download>Download application checklist</a>
        <a class="btn btn-primary" href="{p}files/2-non-disclosure-agreement-ed14.docx" download>Download non-disclosure agreement, edition 14</a>
        <a class="btn btn-primary" href="{p}files/3-health-report-checklist-v4.docx" download>Download health report checklist</a>
      </div>
    </section>
    <section class="section split">
      <div>
        <h2>Getting here and where to stay</h2>
        <p>Linkou Chang Gung Memorial Hospital, No. 5, Fuxing Street, Guishan District, Taoyuan City, Taiwan. From Taoyuan Airport, take the Airport MRT to Chang Gung Memorial Hospital Station (A8). The journey takes about 16–21 minutes.</p>
        <p>Visiting physicians may request a bed in a shared four-person room free of charge, subject to hospital confirmation. Check in at the first-floor reception desk in General Building B, No. 11-5, Wenhua 2nd Road, Guishan District, Taoyuan City. Reception is open daily from 8:00 am to 9:00 pm. Collect the key between 9:00 am and 5:00 pm. For a shorter stay, <a href="https://www.google.com/maps/search/?api=1&amp;query=%E7%A6%8F%E5%AE%B9%E5%A4%A7%E9%A3%AF%E5%BA%97+%E6%A1%83%E5%9C%92%E6%A9%9F%E5%A0%B4%E6%8D%B7%E9%81%8BA8">Fullon Hotel at Airport MRT A8</a> (Google Maps) is connected to the station and can be booked at your own expense.</p>
      </div>
      <div>
        <figure class="figure"><img src="{p}images/campus-map.jpg" alt="Schematic map of the Linkou campus"><figcaption>Linkou campus map.</figcaption></figure>
        <figure class="figure" style="margin-top:16px"><img src="{p}images/dormitory.jpg" alt="Inside the hospital dormitory"><figcaption>Inside the hospital dormitory.</figcaption></figure>
      </div>
    </section>
  </div></main>
"""


VISITS = [
    ("2026", [
        ("飯島靖（Yasushi Iijima）", "Yasushi Iijima",
         "10 月 19–24 日 · 日本聖隷佐倉市民病院骨科",
         "19–24 October · Department of Orthopaedic Surgery, Seirei Sakura Citizen Hospital, Japan",
         "飯島醫師來訪，與脊椎科團隊討論罕見併發症。",
         "Dr. Iijima visited and discussed rare complications with the Linkou Spine Division team.",
         [("iijima-team.jpg", "飯島醫師與林口長庚脊椎科團隊合影。", "Dr. Iijima with the Spine Division team at Linkou.")]),
        ("穂積崇史與武田拓時", "Takashi Hozumi and Takuto Takeda",
         "10 月 26–30 日 · 日本千葉大學",
         "26–30 October · Chiba University, Japan",
         "兩位千葉大學醫師在臺大醫院完成首週研修後，於第二週參訪林口長庚脊椎科。",
         "The two Chiba University physicians visited the Spine Division in the second week of the exchange, after a week at National Taiwan University Hospital.",
         [("chiba-2026-team.jpg", "千葉大學訪問醫師與林口長庚脊椎科團隊合影。", "Dr. Takashi Hozumi and Dr. Takuto Takeda with the Linkou Spine Division team.")]),
        ("台灣脊椎外科醫學會訪問團", "Taiwan Spine Society visiting delegation",
         "3 月 13 日 · 短期交流",
         "13 March · Short-term exchange",
         "來自亞洲五國的醫師參與交流，包括日本的 Ryo Fujita 與 Shuichiro Masuda、韓國的 Gumin Jeong、馬來西亞的 Khoh Phaik Shan、新加坡的 Jiang Lei，以及泰國的 Bunyaporn Wuttiworawanit 與 Kantadon Prateepswangwong。",
         "Physicians from five Asian countries took part, including Ryo Fujita and Shuichiro Masuda from Japan, Gumin Jeong from South Korea, Khoh Phaik Shan from Malaysia, Jiang Lei from Singapore, and Bunyaporn Wuttiworawanit and Kantadon Prateepswangwong from Thailand.",
         [("twss-2026.jpg", "訪問團成員於交流會講授原發性脊椎腫瘤。", "A visiting physician presents a lecture on primary spinal tumors.")]),
        ("Christopher P. Ames, MD", "Christopher P. Ames, MD",
         "3 月 12 日 · 美國加州大學舊金山分校",
         "12 March · University of California, San Francisco, USA",
         "Ames 醫師來訪林口長庚脊椎科。他是 UCSF 神經外科及骨科臨床教授，專長為成人脊椎畸形與脊椎腫瘤手術。",
         "Dr. Ames visited the Spine Division. He is a clinical professor of neurological surgery and orthopaedic surgery at UCSF, with a focus on adult spinal deformity and spinal tumors.",
         [("ames-2026.jpg", "Christopher P. Ames 醫師與林口長庚脊椎科團隊合影。", "Dr. Christopher P. Ames with the Linkou Spine Division team.")]),
        ("CSRS-AP 頸椎講習會與大體手術工作坊", "CSRS-AP cervical spine course and cadaver workshop",
         "2026 年 1 月 17–18 日 · 林口長庚紀念醫院",
         "17–18 January 2026 · Linkou Chang Gung Memorial Hospital",
         "課程由 CSRS-AP、林口長庚骨科部脊椎科、台灣脊椎外科醫學會及台灣脊椎微創醫學會共同舉辦。國際講師包括日本湯川泰紹與三原久範、韓國 Jong-Beom Park、Kyung-Chung Kang、Kang Taek Lim 與 Jae Jun Yang，以及新加坡 Gabriel Liu。",
         "The course was organized jointly by CSRS-AP, the Spine Division, the Taiwan Spine Society and the Taiwan Society of Minimally Invasive Spine Surgery. International faculty included Yasutsugu Yukawa and Hisanori Mihara from Japan, Jong-Beom Park, Kyung-Chung Kang, Kang Taek Lim and Jae Jun Yang from South Korea, and Gabriel Liu from Singapore.",
         [("csrs-foyer.jpg", "會議廳外，與會醫師在展區交流。", "Conference delegates in the exhibition area."),
          ("csrs-workshop.jpg", "頸椎大體手術工作坊講師與學員合影。", "Faculty and participants at the cervical spine cadaver workshop."),
          ("csrs-faculty.jpg", "工作坊休息時，國際講師合影。", "Workshop faculty during a break.")]),
    ]),
    ("2025", [
        ("水谷雅哉與山縣寛之", "Masaya Mizutani and Hiroyuki Yamagata",
         "2025 年 11 月 10 至 14 日 · 日本千葉大學骨科",
         "10–14 November 2025 · Department of Orthopaedic Surgery, Chiba University, Japan",
         "水谷醫師在林口長庚觀摩脊椎手術，並在病例討論會上分享千葉大學的研究。",
         "Dr. Mizutani observed spine surgery and presented research from Chiba University at the division case conference.",
         [("mizutani-2025.jpg", "千葉大學參訪期間，於林口長庚會議室交流。", "Certificate presentation in the conference room during the Chiba University exchange.")]),
        ("Femi Olu Taiwo", "Femi Olu Taiwo",
         "院方核准進修期間：2025 年 8 月 1 日至 11 月 1 日 · 奈及利亞 Jos University Teaching Hospital",
         "Approved fellowship: 1 August–1 November 2025 · Jos University Teaching Hospital, Nigeria",
         "Taiwo 醫師繼 2015 年在林口長庚脊椎科進修後，於 2025 年再度來訪，重點為微創脊椎手術與脊椎側彎。",
         "After an initial fellowship in 2015, Dr. Taiwo returned in 2025 for further training in minimally invasive spine surgery and scoliosis.",
         [("taiwo-2025.jpg", "Taiwo 醫師與林口長庚脊椎科團隊合影。", "Dr. Taiwo with the Linkou Spine Division team.")]),
        ("Tomonori Morita 與 Toru Doi", "Tomonori Morita and Toru Doi",
         "3 月 11 日 · 日本 JSSR 交流計畫",
         "11 March · JSSR travelling fellowship, Japan",
         "札幌醫科大學的 Morita 醫師與東京女子醫科大學的 Doi 醫師透過 JSSR 交流計畫來訪。",
         "Dr. Tomonori Morita of Sapporo Medical University and Dr. Toru Doi of Tokyo Women’s Medical University visited through the JSSR exchange program.",
         []),
    ]),
    ("2024", [
        ("日本醫師參訪", "Japanese visiting physicians",
         "2024 年 11 月 19 日",
         "19 November 2024",
         "日本訪問醫師與林口長庚脊椎科團隊交流。",
         "Japanese visiting physicians met the Linkou Spine Division team.",
         [("japanese-2024.jpg", "日本訪問醫師與林口長庚脊椎科團隊合影。", "Japanese visiting physicians with the Linkou Spine Division.")]),
        ("單一體位側方脊椎手術論壇", "Single-position lateral approach spine surgery forum",
         "2024 年 11 月 16 日 · 林口長庚紀念醫院",
         "16 November 2024 · Linkou Chang Gung Memorial Hospital",
         "林口長庚與台灣脊椎外科醫學會合辦。講者包括新加坡的 Jacob Oh、澳洲的 John Choi 與 Steven Yang，以及泰國的 Padungcharn Nivatpumin。",
         "The hospital and the Taiwan Spine Society jointly organized the forum. Speakers included Jacob Oh from Singapore, John Choi and Steven Yang from Australia, and Padungcharn Nivatpumin from Thailand.",
         [("forum-2024.jpg", "論壇講者與主辦團隊合影。", "Forum speakers and hosts at Linkou Chang Gung Memorial Hospital."),
          ("forum-poster.jpg", "論壇中英文海報。", "Bilingual forum poster.")]),
        ("Takeo Furuya", "Takeo Furuya",
         "2024 年 11 月 4 日至 10 日 · 日本千葉大學醫院骨科",
         "4–10 November 2024 · Chiba University Hospital, Japan",
         "Furuya 醫師在林口長庚脊椎科短期進修，專長為頸椎與脊髓疾病，此行關心術後復健、追蹤照護與手術團隊分工。",
         "Dr. Furuya undertook a short-term clinical fellowship. His specialty is cervical spine and spinal cord disorders. The visit focused on postoperative rehabilitation, follow-up care and team roles.",
         [("furuya-2024.jpg", "Furuya 醫師與林口長庚脊椎科團隊合影。", "Dr. Furuya with the Linkou Spine Division team.")]),
        ("中野正人（Masato Nakano）", "Masato Nakano",
         "2024 年 10 月 21 日 · 日本 JSSR 訪問學者計畫",
         "21 October 2024 · JSSR Visiting Scholar Program, Japan",
         "高岡市民病院骨科中野醫師參訪本科，學術主題為骨質疏鬆患者的脊椎手術規劃與治療。",
         "Dr. Masato Nakano of Takaoka City Hospital visited the division. His program focused on surgical planning and treatment for patients with osteoporosis.",
         []),
        ("May Faye De Vera Quinto", "May Faye De Vera Quinto",
         "2024 年 9 月 1 日至 2025 年 5 月 1 日 · 菲律賓",
         "1 September 2024–1 May 2025 · Philippines",
         "Quinto 醫師在林口長庚脊椎科進行為期八個月的脊椎外科臨床進修。",
         "Dr. Quinto undertook an eight-month clinical fellowship in spine surgery at Linkou Chang Gung Memorial Hospital.",
         [("may-meeting.jpg", "Quinto 醫師進修期間與脊椎科團隊於會議室合影。", "Dr. Quinto with the spine team in the conference room during her fellowship.")]),
        ("相澤教授與東北大學訪問團", "Professor Aizawa and the Tohoku University delegation",
         "2024 年 7 月 · 日本東北大學",
         "July 2024 · Tohoku University, Japan",
         "東北大學骨科主任相澤俊峰教授與脊椎團隊來訪。團員包括橋本功、高橋康平、八幡健一郎、大野木孝嘉與 Junya Kusakabe 醫師。部分團員觀摩手術，並參加北區脊椎學術會議。",
         "Professor Toshimi Aizawa, chair of orthopaedic surgery at Tohoku University, visited with Drs Ko Hashimoto, Kohei Takahashi, Kenichiro Yahata, Takahiro Onoki and Junya Kusakabe. Some delegates observed surgery and attended the Northern Taiwan regional spine meeting.",
         [("tohoku-2024.jpg", "東北大學訪問團與林口長庚團隊合影。", "The Tohoku University delegation with the Linkou Chang Gung team.")]),
        ("田中靖久教授", "Professor Yasuhisa Tanaka",
         "2024 年 3 月 14 日 · 日本東北中央病院",
         "14 March 2024 · Tohoku Central Hospital, Japan",
         "田中靖久教授來訪，時任日本東北中央病院院長。",
         "Professor Yasuhisa Tanaka, then director of Tohoku Central Hospital, visited the division.",
         [("tanaka-2024.jpg", "合照中央為田中靖久教授。", "Professor Yasuhisa Tanaka, center, during the visit.")]),
        ("Sung Cheol Park 與 Hyung Rae Lee", "Sung Cheol Park and Hyung Rae Lee",
         "2024 年 3 月 13、14 日 · 台灣脊椎外科醫學會訪問計畫",
         "13–14 March 2024 · Taiwan Spine Society visiting fellowship",
         "Park 醫師與 Lee 醫師於 3 月 13 日觀摩手術，14 日參加脊椎科晨會。",
         "Dr. Sung Cheol Park and Dr. Hyung Rae Lee observed surgery on 13 March and attended the morning conference on 14 March.",
         [("park-lee-2024.jpg", "兩位醫師在訪問行程中的列車合影。", "Dr. Sung Cheol Park and Dr. Hyung Rae Lee during the fellowship.")]),
    ]),
    ("2023", [
        ("北川恭太（Kyota Kitagawa）", "Kyota Kitagawa",
         "10 月 30 日至 11 月 3 日 · 日本千葉大學骨科",
         "30 October–3 November · Chiba University, Japan",
         "北川醫師觀摩脊椎手術，並在研修報告中比較台灣與日本在術前影像及植入物選擇上的差異。",
         "Dr. Kitagawa observed spine surgery and compared preoperative imaging and implant choice in Taiwan and Japan.",
         []),
        ("南洋理工大學與長庚大學參訪研究中心", "Nanyang Technological University and Chang Gung University research visit",
         "2023 年 10 月 20 日",
         "20 October 2023",
         "新加坡南洋理工大學 Wei Tech Ang 教授與團隊、長庚大學吳侃教授參訪骨骼關節研究中心。",
         "Professor Wei Tech Ang and colleagues from Nanyang Technological University, and Professor Kan Wu of Chang Gung University, visited the Bone and Joint Research Center.",
         [("ntu-2023.jpg", "參訪團隊與研究人員合影。", "The visiting delegation and the host research team.")]),
    ]),
    ("2019", [
        ("海村朋孝（Tomotaka Umimura）", "Tomotaka Umimura",
         "2019 年 10 月 28 日至 11 月 1 日 · 日本千葉大學",
         "28 October–1 November 2019 · Chiba University, Japan",
         "海村醫師觀摩手術，並於病例討論會報告病例，與團隊討論脊椎內視鏡手術。",
         "Dr. Umimura observed spine surgery, presented a case from his practice and discussed endoscopic spine surgery with the team.",
         []),
        ("Efe Levent Aras 與 Sri Krishna Chaitanya Kondety", "Efe Levent Aras and Sri Krishna Chaitanya Kondety",
         "2019 年 3 月 26 日至 4 月 3 日 · 亞太脊椎學會巡迴研修",
         "26 March–3 April 2019 · Asia Pacific Spine Society travelling fellowship",
         "兩位醫師參與脊椎病例討論，並觀摩導航輔助腰椎融合術及椎體成形術。",
         "The two physicians attended spine case conferences and observed navigation-assisted lumbar fusion and vertebroplasty.",
         []),
    ]),
    ("2018", [
        ("角谷賢一朗與名越慈人", "Kenichiro Kakutani and Narihito Nagoshi",
         "11 月 15 日 · 日本 JSSR 單日交流",
         "15 November · JSSR one-day exchange, Japan",
         "兩位醫師參加上午脊椎晨會，並與科內團隊交流。",
         "Dr. Kakutani and Dr. Nagoshi attended the morning conference and met the division team.",
         []),
        ("井上雅寛（Masahiro Inoue）", "Masahiro Inoue",
         "2018 年 10 月 22 日至 26 日 · 日本千葉大學",
         "22–26 October 2018 · Chiba University, Japan",
         "井上醫師觀摩頸椎椎板成形術、頸椎人工椎間盤置換術及腰椎內視鏡手術。",
         "Dr. Inoue observed cervical laminoplasty, cervical disc replacement and lumbar endoscopic surgery.",
         []),
        ("Arun Kumar Kaliya Perumal", "Arun Kumar Kaliya Perumal",
         "2018 年 7 月 27 日重訪 · 印度",
         "Return visit on 27 July 2018 · India",
         "Arun 醫師於 2014 年以國際訪問醫師身分到長庚脊椎科研修，2016 至 2017 年再接受臨床訓練，2018 年重訪林口長庚。",
         "Dr. Arun undertook an international spine fellowship at Chang Gung in 2014 and further clinical training in 2016–2017. He returned on 27 July 2018.",
         [("arun-2018.jpg", "Arun Kumar Kaliya Perumal 醫師重訪林口長庚時留影。", "Dr. Arun Kumar Kaliya Perumal during his return visit.")]),
    ]),
    ("2017", [
        ("Todd J. Albert 教授", "Professor Todd J. Albert",
         "2017 年 11 月 · 來台演講",
         "November 2017 · Lecture visit to Taiwan",
         "Albert 教授訪台演講。他專長頸椎疾病，曾任 Thomas Jefferson University Hospital 骨科主任、Rothman Institute 院長，以及紐約特別外科醫院外科總負責人。",
         "Professor Albert visited Taiwan to give a lecture. He specializes in cervical spine disorders and has served as chair of orthopaedic surgery at Thomas Jefferson University Hospital, president of the Rothman Institute, and surgeon-in-chief at Hospital for Special Surgery in New York.",
         [("albert-2017.jpg", "Todd J. Albert 教授訪台演講期間留影。", "Professor Todd J. Albert during the lecture visit to Taiwan.")]),
        ("千葉大學與 JSSR 訪問醫師", "Chiba University and JSSR visiting physicians",
         "11 月 5 日、13 日 · 日本",
         "5 and 13 November · Japan",
         "11 月 5 日接待千葉大學訪問團。木下英幸醫師於 11 月 6 至 10 日觀摩腰椎融合、脊椎減壓及頸椎前路手術。11 月 13 日另接待日本 JSSR 訪問醫師。",
         "The division welcomed the Chiba University delegation on 5 November. From 6 to 10 November, Dr. Hideyuki Kinoshita observed lumbar fusion, spinal decompression and anterior cervical surgery. A JSSR delegation visited on 13 November.",
         [("japan-2017.jpg", "日本訪問醫師與接待團隊合影。", "Japanese visiting physicians with the host team."),
          ("jssr-2017.jpg", "臨床觀摩期間，訪問醫師與接待團隊合影。", "Visiting physicians and hosts during the clinical visit.")]),
    ]),
    ("2016", [
        ("日本訪問醫師", "Visiting physicians from Japan",
         "10 月 20 日 · 日本",
         "20 October · Japan",
         "日本訪問醫師來林口長庚脊椎科進行臨床交流。",
         "Visiting physicians from Japan joined the Spine Division for a clinical exchange.",
         [("japan-2016.jpg", "參訪期間與接待團隊合影。左邊為 Arun Kumar Kaliya Perumal 醫師。", "Dinner with the visitors and hosts. Dr. Arun Kumar Kaliya Perumal is seated on the left.")]),
    ]),
    ("2015", [
        ("JSSR 訪問醫師", "JSSR visiting fellowship",
         "11 月 12 日 · 日本 JSSR 交流計畫",
         "12 November · JSSR program, Japan",
         "林口長庚脊椎科接待日本 JSSR 訪問醫師進行臨床交流。",
         "The Spine Division hosted a clinical exchange with visiting physicians from Japan through the JSSR program.",
         [("jssr-2015.jpg", "參訪期間的室內合影。", "Indoor group photograph during the JSSR exchange.")]),
    ]),
]


# Chronological gallery. Each date is taken from an existing caption or visit record.
# Visitor start dates: (month, day); day 0 means the month only is known.
VISIT_DATES = {
    "Yasushi Iijima": (10, 19),
    "Takashi Hozumi and Takuto Takeda": (10, 26),
    "Taiwan Spine Society visiting delegation": (3, 13),
    "Christopher P. Ames, MD": (3, 12),
    "CSRS-AP cervical spine course and cadaver workshop": (1, 17),
    "Masaya Mizutani and Hiroyuki Yamagata": (11, 10),
    "Femi Olu Taiwo": (8, 1),
    "Tomonori Morita and Toru Doi": (3, 11),
    "Japanese visiting physicians": (11, 19),
    "Single-position lateral approach spine surgery forum": (11, 16),
    "Takeo Furuya": (11, 4),
    "Masato Nakano": (10, 21),
    "May Faye De Vera Quinto": (9, 1),
    "Professor Aizawa and the Tohoku University delegation": (7, 0),
    "Professor Yasuhisa Tanaka": (3, 14),
    "Sung Cheol Park and Hyung Rae Lee": (3, 13),
    "Kyota Kitagawa": (10, 30),
    "Nanyang Technological University and Chang Gung University research visit": (10, 20),
    "Tomotaka Umimura": (10, 28),
    "Efe Levent Aras and Sri Krishna Chaitanya Kondety": (3, 26),
    "Kenichiro Kakutani and Narihito Nagoshi": (11, 15),
    "Masahiro Inoue": (10, 22),
    "Arun Kumar Kaliya Perumal": (7, 27),
    "Professor Todd J. Albert": (11, 0),
    "Chiba University and JSSR visiting physicians": (11, 5),
    "Visiting physicians from Japan": (10, 20),
    "JSSR visiting fellowship": (11, 12),
}

# Visitor photo captions as displayed dates.
VISIT_PHOTO_DATES = {
    "iijima-team.jpg": ("2026 年 10 月 19–24 日", "19–24 October 2026"),
    "chiba-2026-team.jpg": ("2026 年 10 月 26–30 日", "26–30 October 2026"),
    "twss-2026.jpg": ("2026 年 3 月 13 日", "13 March 2026"),
    "ames-2026.jpg": ("2026 年 3 月 12 日", "12 March 2026"),
    "csrs-foyer.jpg": ("2026 年 1 月 17–18 日", "17–18 January 2026"),
    "csrs-workshop.jpg": ("2026 年 1 月 17–18 日", "17–18 January 2026"),
    "csrs-faculty.jpg": ("2026 年 1 月 17–18 日", "17–18 January 2026"),
    "mizutani-2025.jpg": ("2025 年 11 月 10–14 日", "10–14 November 2025"),
    "taiwo-2025.jpg": ("2025 年 8 月 1 日–11 月 1 日", "1 August–1 November 2025"),
    "japanese-2024.jpg": ("2024 年 11 月 19 日", "19 November 2024"),
    "forum-2024.jpg": ("2024 年 11 月 16 日", "16 November 2024"),
    "forum-poster.jpg": ("2024 年 11 月 16 日", "16 November 2024"),
    "furuya-2024.jpg": ("2024 年 11 月 4–10 日", "4–10 November 2024"),
    "may-meeting.jpg": ("2024 年 9 月 1 日–2025 年 5 月 1 日", "1 September 2024–1 May 2025"),
    "tohoku-2024.jpg": ("2024 年 7 月", "July 2024"),
    "tanaka-2024.jpg": ("2024 年 3 月 14 日", "14 March 2024"),
    "park-lee-2024.jpg": ("2024 年 3 月 13–14 日", "13–14 March 2024"),
    "ntu-2023.jpg": ("2023 年 10 月 20 日", "20 October 2023"),
    "arun-2018.jpg": ("2018 年 7 月 27 日", "27 July 2018"),
    "albert-2017.jpg": ("2017 年 11 月", "November 2017"),
    "japan-2017.jpg": ("2017 年 11 月", "November 2017"),
    "jssr-2017.jpg": ("2017 年 11 月", "November 2017"),
    "japan-2016.jpg": ("2016 年 10 月 20 日", "20 October 2016"),
    "jssr-2015.jpg": ("2015 年 11 月 12 日", "12 November 2015"),
}

PHOTO_DESCRIPTION_OVERRIDES = {
    "jssr-2015.jpg": ("JSSR 訪問醫師參訪期間的室內合影。", "Indoor group photograph during the JSSR exchange."),
    "twss-2026.jpg": ("台灣脊椎外科醫學會訪問團成員講授原發性脊椎腫瘤。", "A member of the Taiwan Spine Society visiting delegation lectures on primary spinal tumors."),
    "csrs-foyer.jpg": ("CSRS-AP 頸椎講習會，與會醫師在會議廳外展區交流。", "CSRS-AP cervical spine course delegates in the exhibition area."),
    "csrs-workshop.jpg": ("CSRS-AP 頸椎大體手術工作坊講師與學員合影。", "Faculty and participants at the CSRS-AP cervical spine cadaver workshop."),
    "csrs-faculty.jpg": ("CSRS-AP 頸椎工作坊休息時，國際講師合影。", "International faculty during a break at the CSRS-AP cervical spine workshop."),
    "mizutani-2025.jpg": ("千葉大學參訪期間，於林口長庚會議室頒贈證書。", "Certificate presentation in the conference room during the Chiba University exchange."),
    "forum-2024.jpg": ("單一體位側方脊椎手術論壇講者與主辦團隊合影。", "Speakers and hosts at the single-position lateral approach spine surgery forum."),
    "forum-poster.jpg": ("單一體位側方脊椎手術論壇中英文海報。", "Bilingual poster for the single-position lateral approach spine surgery forum."),
    "tanaka-2024.jpg": ("田中靖久教授來訪合影，中央為田中教授。", "Group photograph during Professor Yasuhisa Tanaka's visit; Professor Tanaka is in the center."),
    "park-lee-2024.jpg": ("Sung Cheol Park 與 Hyung Rae Lee 醫師在訪問行程中的列車合影。", "Dr. Sung Cheol Park and Dr. Hyung Rae Lee on a train during their visit."),
    "ntu-2023.jpg": ("南洋理工大學與長庚大學參訪團隊和研究人員合影。", "Visitors from Nanyang Technological University and Chang Gung University with the host research team."),
    "japan-2017.jpg": ("日本訪問醫師與接待團隊合影。", "Japanese visiting physicians with the host team."),
    "japan-2016.jpg": ("日本訪問醫師與接待團隊聚餐合影，左邊為 Arun Kumar Kaliya Perumal 醫師。", "Dinner with visiting physicians from Japan and their hosts; Dr. Arun Kumar Kaliya Perumal is seated on the left."),
    "jssr-2017.jpg": ("千葉大學與 JSSR 交流期間，訪問醫師與接待團隊進行臨床觀摩。", "Visiting physicians and hosts during the Chiba University and JSSR clinical exchange."),
    "intl-202511-visit-dinner-group.jpg": ("千葉大學來訪週聚餐合影。", "Group photograph at dinner during the Chiba University visit week."),
    "intl-visitors-dinner.jpg": ("飯島醫師來訪期間與林口長庚脊椎科團隊合影。", "Dr. Iijima with the Spine Division team at Linkou."),
    "intl-20261030-gift.jpg": ("千葉大學醫師參訪，交流致贈紀念品。", "Exchange of gifts during the Chiba University visit."),
    "intl-20261030-certificates.jpg": ("千葉大學醫師參訪，交流頒贈證書。", "Certificates presented during the Chiba University visit."),
    "intl-20261030-handshake.jpg": ("千葉大學醫師參訪，交流握手致意。", "Handshake during the Chiba University visit."),
}

# Lower-resolution cropped copies: duplicate -> retained full image.
GALLERY_DUPLICATES = {
    "chiba-2026-team.jpg": "intl-20261030-meeting-room.jpg",
    "iijima-team.jpg": "intl-visitors-dinner.jpg",
}

GALLERY_PHOTO_DATES = {
    "intl-20241116-forum-group.jpg": (2024, 11, 16, "2024 年 11 月 16 日", "16 November 2024"),
    "intl-20240713-tohoku-meeting.jpg": (2024, 7, 13, "2024 年 7 月 13 日", "13 July 2024"),
    "intl-20250311-jssr.jpg": (2025, 3, 11, "2025 年 3 月 11 日", "11 March 2025"),
    "intl-202511-visit-dinner-table.jpg": (2025, 11, 0, "2025 年 11 月", "November 2025"),
    "intl-202511-visit-dinner-group.jpg": (2025, 11, 0, "2025 年 11 月", "November 2025"),
    "intl-20261030-meeting-room.jpg": (2026, 10, 30, "2026 年 10 月 30 日", "30 October 2026"),
    "intl-20261030-gift.jpg": (2026, 10, 30, "2026 年 10 月 30 日", "30 October 2026"),
    "intl-20261030-certificates.jpg": (2026, 10, 30, "2026 年 10 月 30 日", "30 October 2026"),
    "intl-20261030-handshake.jpg": (2026, 10, 30, "2026 年 10 月 30 日", "30 October 2026"),
    "intl-visitors-dinner.jpg": (2026, 10, 19, "2026 年 10 月 19–24 日", "19–24 October 2026"),
}


def visit_date(year, visit):
    name = visit[1]
    if name not in VISIT_DATES:
        return (int(year) if str(year).isdigit() else 0, 0, 0)
    month, day = VISIT_DATES[name]
    return (int(year), month, day)


def sorted_visits():
    return [
        (year, sorted(visits, key=lambda v: visit_date(year, v), reverse=True))
        for year, visits in sorted(VISITS, key=lambda item: int(item[0]) if str(item[0]).isdigit() else 0, reverse=True)
    ]


def unified_gallery_photos():
    import re as _re
    entries = []
    for src, zh, en in INTL_PHOTOS + EVENT_PHOTOS:
        date = GALLERY_PHOTO_DATES.get(src)
        if date is None:
            m = _re.match(r"event-(\d{4})(\d{2})(\d{2})-", src)
            if m:
                y, mo, d = map(int, m.groups())
                date = (y, mo, d, zh.split(" · ", 1)[0], en.split(" · ", 1)[0])
        dz = zh.split(" · ", 1)[1] if " · " in zh else zh
        de = en.split(" · ", 1)[1] if " · " in en else en
        dz, de = PHOTO_DESCRIPTION_OVERRIDES.get(src, (dz, de))
        entries.append(("gallery/" + src, date, dz, de))
    for year, visits in VISITS:
        for visit in visits:
            for src, zh, en in visit[6]:
                if src in GALLERY_DUPLICATES:
                    continue
                y, mo, d = visit_date(year, visit)
                dates = VISIT_PHOTO_DATES.get(src)
                date = (y, mo, d, dates[0], dates[1]) if dates else None
                if src in ("japan-2017.jpg", "jssr-2017.jpg"):
                    date = (y, mo, 0, dates[0], dates[1])
                zh, en = PHOTO_DESCRIPTION_OVERRIDES.get(src, (zh, en))
                entries.append(("fellows/" + src, date, zh, en))
    seen = set()
    unique = []
    for entry in entries:
        src = entry[0]
        if src.rsplit("/", 1)[-1] in ("intl-visitors-group.jpg", "intl-2024-takeo-furuya.jpg"):
            continue
        if src not in seen:
            seen.add(src)
            unique.append(entry)
    return sorted(unique, key=lambda x: tuple(x[1][:3]) if x[1] else (0, 0, 0), reverse=True)

def past(lang: str) -> str:
    p = "../../" if lang == "zh" else "../../../"
    back = f"{p}fellowship/" if lang == "zh" else f"{p}en/fellowship/"
    blocks = []
    for year, visits in sorted_visits():
        blocks.append(f'<p class="year-label">{year}</p>')
        for zh_name, en_name, zh_when, en_when, zh_text, en_text, photos in visits:
            name = zh_name if lang == "zh" else en_name
            when = zh_when if lang == "zh" else en_when
            text = zh_text if lang == "zh" else en_text
            blocks.append(f'<article class="visit"><h3>{e(name)}</h3><p class="when">{e(when)}</p><p>{e(text)}</p></article>')
    if lang == "zh":
        return f"""
  <section class="page-hero"><div class="wrap"><p class="eyebrow">歷年訪問醫師</p><h1>歷年來訪與學術交流</h1><p>以下記錄來訪林口長庚的醫師與訪問團，以及歷年舉辦的學術課程。</p></div></section>
  <main id="content"><div class="wrap">
    {''.join(blocks)}
  </div></main>
"""
    return f"""
  <section class="page-hero"><div class="wrap"><p class="eyebrow">Past fellows and visiting physicians</p><h1>Physicians who visited the division</h1><p>The following records physicians and delegations who have visited Linkou, as well as academic courses held here over the years.</p></div></section>
  <main id="content"><div class="wrap">
    {''.join(blocks)}
  </div></main>
"""


def patients(lang: str) -> str:
    p = "../" if lang == "zh" else "../../"
    contact = f"{p}contact/" if lang == "zh" else f"{p}en/contact/"
    if lang == "zh":
        return f"""
  <section class="page-hero"><div class="wrap"><p class="eyebrow">病人專區</p><h1>就醫前可以準備的事</h1><p>團隊會先了解症狀與影像檢查，再和您討論非手術治療與手術的選擇。</p></div></section>
  <main id="content"><div class="wrap">
    <section class="section"><h2>共同決定治療方式</h2>
      <p>每個病人的情況不同。團隊會說明各種治療的目的、可能的風險與其他選擇，協助您和家人安心做決定。</p>
    </section>
    <section class="section"><h2>來院就醫</h2>
      <ul>
        <li>建議準備過去的病歷、X 光、電腦斷層或核磁共振影像，以及目前使用的藥物清單與過敏紀錄。</li>
        <li>請在就醫時詢問可能的費用，了解後再決定治療方式。</li>
        <li>門診掛號請使用長庚網路掛號，並選擇林口長庚紀念醫院。</li>
      </ul>
      <p><a class="btn btn-solid" href="https://register.cgmh.org.tw/">長庚網路掛號</a></p>
    </section>
    <section class="section warning-signs" id="warning-signs" aria-labelledby="warning-signs-heading">
      <h2 id="warning-signs-heading">緊急警訊</h2>
      <p class="warning-intro">脊椎手術或治療後，如果出現下列情況，請儘快就醫。必要的時候可以先到門診或急診：</p>
      <ul>
        <li>手腳無力持續加重</li>
        <li>大小便失禁、解不出尿，或會陰部（胯下）麻木</li>
        <li>背痛合併發燒，或傷口紅腫、流膿</li>
        <li>疼痛非常嚴重，而且無法緩解</li>
        <li>新發生的外傷，例如跌倒或撞擊後疼痛明顯加重</li>
      </ul>
      <p class="warning-reassurance">傷口周圍麻麻的很常見，多半是主觀感覺，請放心。這不是上述需要儘快就醫的警訊。</p>
    </section>
    <section class="section"><h2>治療或恢復期間</h2>
      <p>如果您有任何疑問，歡迎回門診與我們討論。若出現新的手腳無力、明顯加重的麻木，或其他需要立即處理的警訊，請儘快就醫。必要的時候可以先到門診或急診。</p>
    </section>
  </div></main>
"""
    return f"""
  <section class="page-hero"><div class="wrap"><p class="eyebrow">For patients</p><h1>Preparing for a visit</h1><p>We review your symptoms and imaging findings with you, then discuss non-surgical and surgical treatment options.</p></div></section>
  <main id="content"><div class="wrap">
    <section class="section"><h2>Choosing treatment together</h2>
      <p>Every patient’s situation is different. The team will explain the purpose of each treatment, its possible risks and the alternatives, so you and your family can make an informed decision.</p>
    </section>
    <section class="section"><h2>Coming for care</h2>
      <ul>
        <li>Please bring previous medical records, any X-rays, CT or MRI images, and a list of current medications and allergies.</li>
        <li>Please ask about expected costs during the visit so that you understand them before deciding on treatment.</li>
        <li>For outpatient appointments, use Chang Gung online registration and select Linkou Chang Gung Memorial Hospital.</li>
      </ul>
      <p><a class="btn btn-solid" href="https://register.cgmh.org.tw/">Chang Gung online registration</a></p>
    </section>
    <section class="section warning-signs" id="warning-signs" aria-labelledby="warning-signs-heading">
      <h2 id="warning-signs-heading">Warning Signs</h2>
      <p class="warning-intro">After spine surgery or treatment, seek care promptly if you have any of the following. If needed, you can go to the clinic or the emergency department first:</p>
      <ul>
        <li>Weakness in the arms or legs that keeps getting worse</li>
        <li>Loss of bowel or bladder control, inability to urinate, or numbness in the groin or saddle area</li>
        <li>Back pain with fever, or redness, swelling, or discharge from the wound</li>
        <li>Very severe pain that you cannot control</li>
        <li>A new injury, such as a fall or blow, followed by clearly worse pain</li>
      </ul>
      <p class="warning-reassurance">Numbness around the surgical wound is common and is a subjective feeling. Please be reassured. It is not one of the warning signs above.</p>
    </section>
    <section class="section"><h2>During treatment or recovery</h2>
      <p>If you have questions, please return to the outpatient clinic to discuss them with us. If you develop new weakness in the arms or legs, significantly worsening numbness, or other warning signs that need immediate attention, seek care promptly. If needed, you can go to the clinic or the emergency department first.</p>
    </section>
  </div></main>
"""


def contact(lang: str) -> str:
    p = "../" if lang == "zh" else "../../"
    if lang == "zh":
        return f"""
  <section class="page-hero"><div class="wrap"><p class="eyebrow">聯絡與掛號</p><h1>院區、交通與門診</h1><p>林口長庚紀念醫院，桃園市龜山區復興街 5 號。</p></div></section>
  <main id="content"><div class="wrap">
    <section class="section split">
      <div>
        <h2>掛號</h2>
        <p>門診請使用長庚網路掛號，選擇林口長庚紀念醫院。</p>
        <p><a class="btn btn-solid" href="https://register.cgmh.org.tw/">長庚網路掛號</a></p>
        <h2>訪問醫師</h2>
        <p>研修與訪問請寄信至 {email_link()}。</p>
      </div>
      <figure class="figure">
        <img src="{p}images/campus-map.jpg" alt="林口院區英文示意地圖">
        <figcaption>林口院區示意圖（英文標示）。</figcaption>
      </figure>
    </section>
    <section class="section">
      <h2>交通方式</h2>
      <ul>
        <li>從桃園機場第一航廈（A12）或第二航廈（A13），搭乘往台北方向的機場捷運直達車，至長庚醫院站（A8）。</li>
        <li>從台北車站（A1），搭乘機場捷運直達車或普通車至長庚醫院站（A8）。</li>
        <li>從高鐵桃園站（A18），可搭乘往台北方向的普通車或延伸直達車。一般直達車不停靠 A18。</li>
      </ul>
    </section>
    <section class="section">
      <h2>骨科病房</h2>
      <p>骨科主要病房位於復健大樓：七樓 7H、7G，六樓 6H、6G。骨科部門診位於復健大樓一樓 27 區。</p>
    </section>
  </div></main>
"""
    return f"""
  <section class="page-hero"><div class="wrap"><p class="eyebrow">Contact and appointments</p><h1>Campus, directions and clinic visits</h1><p>Linkou Chang Gung Memorial Hospital, No. 5, Fuxing Street, Guishan District, Taoyuan City, Taiwan.</p></div></section>
  <main id="content"><div class="wrap">
    <section class="section split">
      <div>
        <h2>Appointments</h2>
        <p>For outpatient visits, use Chang Gung online registration and select Linkou Chang Gung Memorial Hospital.</p>
        <p><a class="btn btn-solid" href="https://register.cgmh.org.tw/">Chang Gung online registration</a></p>
        <h2>Visiting physicians</h2>
        <p>For fellowship and visiting inquiries, email {email_link()}.</p>
      </div>
      <figure class="figure">
        <img src="{p}images/campus-map.jpg" alt="Schematic map of the Linkou campus">
        <figcaption>Linkou campus map.</figcaption>
      </figure>
    </section>
    <section class="section">
      <h2>Getting here</h2>
      <ul>
        <li>From Taoyuan Airport Terminal 1 (A12) or Terminal 2 (A13), take a Taipei-bound Airport MRT Express to Chang Gung Memorial Hospital Station (A8).</li>
        <li>From Taipei Main Station (A1), take an Airport MRT Express or Commuter train to Chang Gung Memorial Hospital Station (A8).</li>
        <li>From Taoyuan HSR Station (A18), take a Taipei-bound Commuter train or an Extended Express. Regular Express trains do not stop at A18.</li>
      </ul>
    </section>
    <section class="section">
      <h2>Orthopaedic wards</h2>
      <p>The main orthopaedic wards are in the Rehabilitation Building: 7H and 7G on the seventh floor, and 6H and 6G on the sixth floor. The orthopaedic outpatient clinics are in Area 27 on the first floor of the Rehabilitation Building.</p>
    </section>
  </div></main>
"""



INTL_PHOTOS = [
    ("intl-20241116-forum-group.jpg", "2024 年 11 月 16 日 · 單一體位側方脊椎手術論壇團體合照。", "16 November 2024 · Group photograph at the single-position lateral spine surgery forum."),
    ("intl-20240713-tohoku-meeting.jpg", "2024 年 7 月 13 日 · 東北大學脊椎交流會議。", "13 July 2024 · Tohoku University spine exchange meeting."),
    ("intl-20250311-jssr.jpg", "2025 年 3 月 11 日 · JSSR 交流，林口長庚。", "11 March 2025 · JSSR exchange at Linkou Chang Gung."),
    ("intl-202511-visit-dinner-table.jpg", "2025 年 11 月 · 千葉大學來訪週聚餐。", "November 2025 · Dinner during the Chiba University visit week."),
    ("intl-202511-visit-dinner-group.jpg", "2025 年 11 月 · 來訪週聚餐合影。", "November 2025 · Group photograph at the visit-week dinner."),
    ("intl-20261030-meeting-room.jpg", "2026 年 10 月 30 日 · 千葉大學醫師參訪，會議室團體合照。", "30 October 2026 · Chiba University visit, group photograph in the meeting room."),
    ("intl-20261030-gift.jpg", "2026 年 10 月 30 日 · 參訪交流致贈紀念品。", "30 October 2026 · Exchange of gifts during the visit."),
    ("intl-20261030-certificates.jpg", "2026 年 10 月 30 日 · 參訪交流致贈證書。", "30 October 2026 · Certificates presented during the visit."),
    ("intl-20261030-handshake.jpg", "2026 年 10 月 30 日 · 參訪交流握手致意。", "30 October 2026 · Handshake during the visit."),
    ("intl-visitors-dinner.jpg", "來訪交流聚餐合影。", "Group photograph at a dinner with visiting physicians."),
]

EVENT_PHOTOS = [
    ("event-20181110-nassa-faculty.jpg", "2018 年 11 月 10 日 · 北亞脊椎研討會（NASSA）與會醫師合影。", "10 November 2018 · Faculty group photograph at the North Asia Spine Symposium (NASSA)."),
    ("event-20181110-nassa-welcome.jpg", "2018 年 11 月 10 日 · NASSA 歡迎看板前合影。", "10 November 2018 · Photograph in front of the NASSA welcome banner."),
    ("event-20181110-nassa-hall.jpg", "2018 年 11 月 10 日 · NASSA 會議廳。", "10 November 2018 · The NASSA conference hall."),
    ("event-20181110-nassa-lecture.jpg", "2018 年 11 月 10 日 · NASSA 專題演講。", "10 November 2018 · Lecture at NASSA."),
    ("event-20181110-nassa-speaker.jpg", "2018 年 11 月 10 日 · NASSA 講者。", "10 November 2018 · A speaker at NASSA."),
    ("event-20181110-nassa-faculty-six.jpg", "2018 年 11 月 10 日 · NASSA 與會醫師合影。", "10 November 2018 · Faculty photograph at NASSA."),
    ("event-20181110-nassa-certificates.jpg", "2018 年 11 月 10 日 · NASSA 頒贈證書合影。", "10 November 2018 · Certificate presentation at NASSA."),
    ("event-20181110-nassa-certificate-pair.jpg", "2018 年 11 月 10 日 · NASSA 頒贈證書。", "10 November 2018 · Certificate presentation at NASSA."),
    ("event-20181110-nassa-certificate-presentation.jpg", "2018 年 11 月 10 日 · NASSA 頒贈證書。", "10 November 2018 · Presenting a certificate at NASSA."),
    ("event-20190111-twss-speaker.jpg", "2019 年 1 月 11 日 · 台灣脊椎外科醫學會脊椎醫學研習營開場。", "11 January 2019 · Opening of the Taiwan Spine Society spine workshop."),
    ("event-20190111-twss-audience.jpg", "2019 年 1 月 11 日 · 脊椎醫學研習營會場。", "11 January 2019 · Audience at the spine workshop."),
    ("event-20190111-twss-podium.jpg", "2019 年 1 月 11 日 · 脊椎醫學研習營講者。", "11 January 2019 · Speaker at the spine workshop."),
    ("event-20190111-twss-certificates.jpg", "2019 年 1 月 11 日 · 脊椎醫學研習營證書頒贈。", "11 January 2019 · Certificate presentation at the spine workshop."),
    ("event-20190111-twss-certificate-group.jpg", "2019 年 1 月 11 日 · 脊椎醫學研習營證書合影。", "11 January 2019 · Group photograph with certificates at the spine workshop."),
    ("event-20190111-twss-certificates-group.jpg", "2019 年 1 月 11 日 · 脊椎醫學研習營證書合影。", "11 January 2019 · Group photograph with certificates at the spine workshop."),
]




MIS_FEATURES = [
    ("mis-lateral.jpg", "術前側位 X 光。", "Preoperative lateral radiograph."),
    ("mis-mri-sagittal.jpg", "矢狀面核磁共振影像。", "Sagittal MRI."),
    ("mis-mri-axial.jpg", "橫斷面核磁共振影像。", "Axial MRI."),
    ("mis-implant-model.jpg", "椎間融合器與骨釘模型。", "Model of an interbody cage and pedicle screws."),
    ("mis-scar.jpg", "微創手術後的背部傷口。", "Back incisions after minimally invasive surgery."),
]

THORACIC_FEATURES = [
    ("endo-approach.jpg", "胸椎椎體間清創減壓路徑示意。", "Approach for thoracic interbody debridement and decompression."),
]

ENDO_FEATURES = [
    ("endo-portal.jpg", "內視鏡工作通道。", "Endoscopic working portal."),
    ("endo-view.jpg", "內視鏡手術視野。", "Endoscopic view."),
    ("endo-disc.jpg", "椎間盤與神經位置示意。", "Diagram of the disc and nerve."),
    ("endo-fluoro-1.jpg", "術中 X 光定位。", "Intraoperative fluoroscopic localization."),
    ("endo-fluoro-2.jpg", "術中 X 光定位及器械位置。", "Intraoperative fluoroscopic localization showing instrument position."),
]

TUMOUR_FEATURES = [
    ("tumour-reconstruction.jpg", "脊椎腫瘤切除、標本與重建影像。", "Spinal tumor excision, specimen and reconstruction."),
]

RESEARCH_FEATURES = [
    ("research-patent-implant.jpg", "生物力學與發明專利圖。", "Biomechanics and patent drawing."),
    ("research-patent-screw.jpg", "脊椎固定相關專利圖。", "Patent drawing related to spinal fixation."),
    ("research-bioprinter.jpg", "生物列印設備。", "Bioprinter."),
    ("research-calcium-sulfate.jpg", "硫酸鈣等人工骨醫材。", "Calcium sulfate and other bone-substitute materials."),
    ("research-biomarker.jpg", "紙張分析平台與骨科生物標記偵測。", "Paper-based platform for orthopaedic biomarker detection."),
    ("research-ai-angles.jpg", "人工智慧脊椎角度偵測。", "Artificial intelligence measurement of spinal angles."),
]


def feature_grid(lang: str, photos: list, prefix: str) -> str:
    figs = []
    for src, zh, en in photos:
        cap = zh if lang == "zh" else en
        href = f"{prefix}images/features/{src}"
        figs.append(
            f'<figure><a href="{href}"><img src="{href}" alt="{e(cap)}" loading="lazy"></a>'
            f"<figcaption>{e(cap)}</figcaption></figure>"
        )
    return f'<div class="photo-grid">{"".join(figs)}</div>'


def photo_grid(lang: str, photos: list, prefix: str) -> str:
    figs = []
    for src, zh, en in photos:
        cap = zh if lang == "zh" else en
        href = f"{prefix}images/gallery/{src}"
        figs.append(
            f'<figure><a href="{href}"><img src="{href}" alt="{e(cap)}" loading="lazy"></a>'
            f"<figcaption>{e(cap)}</figcaption></figure>"
        )
    return f'<div class="photo-grid">{"".join(figs)}</div>'


def gallery(lang: str) -> str:
    p = "../" if lang == "zh" else "../../"
    groups = {}
    for src, date, zh, en in unified_gallery_photos():
        year = str(date[0]) if date else "unknown"
        desc = zh if lang == "zh" else en
        if date:
            cap = f"{date[3] if lang == 'zh' else date[4]} · {desc}"
        else:
            cap = f"{'年份未詳' if lang == 'zh' else 'Year unknown'} · {desc}"
        href = f"{p}images/{src}"
        groups.setdefault(year, []).append(
            f'<figure><a href="{href}"><img src="{href}" alt="{e(cap)}" loading="lazy"></a>'
            f"<figcaption>{e(cap)}</figcaption></figure>"
        )
    sections = []
    for year, figs in groups.items():
        heading = year if year != "unknown" else ("年份未詳" if lang == "zh" else "Year unknown")
        sections.append(
            f'    <section class="section" id="year-{year}">\n'
            f'      <h2>{heading}</h2>\n'
            f'      <div class="photo-grid">{"".join(figs)}</div>\n'
            f'    </section>'
        )
    if lang == "zh":
        hero = '<p class="eyebrow">活動剪影</p><h1>國際交流與學術活動</h1><p>記錄本科接待來訪醫師，以及參與研討會與研習營的活動。</p>'
    else:
        hero = '<p class="eyebrow">Gallery</p><h1>International exchange and academic events</h1><p>Photographs of visits to the Spine Division, symposia and courses.</p>'
    body = "\n".join(sections)
    return f"""
  <section class="page-hero"><div class="wrap">{hero}</div></section>
  <main id="content"><div class="wrap">
    <span id="international"></span><span id="events"></span>
{body}
  </div></main>
"""


def build() -> None:
    pages = [
        ("", "home", home,
         "林口長庚紀念醫院骨科部脊椎科",
         "Spine Division | Linkou Chang Gung Memorial Hospital",
         "林口長庚紀念醫院骨科部脊椎科團隊網站。",
         "Team website of the Spine Division, Department of Orthopaedic Surgery, Linkou Chang Gung Memorial Hospital."),
        ("about/", "about/", about,
         "關於脊椎科｜林口長庚脊椎科",
         "About the Division | Linkou Spine Division",
         "林口長庚脊椎科的照護範圍、手術量與醫院資訊。",
         "Scope of care, surgical volume and hospital information for the Linkou Spine Division."),
        ("team/", "team/", team,
         "醫師團隊｜林口長庚脊椎科",
         "Team | Linkou Spine Division",
         "林口長庚脊椎科十三位醫師。",
         "The thirteen physicians of the Linkou Spine Division."),
        ("research/", "research/", research,
         "研究與論文｜林口長庚脊椎科",
         "Research and Publications | Linkou Spine Division",
         "林口長庚脊椎科的研究影像、獎項與本科論文。",
         "Research images, awards and publications of the Linkou Spine Division."),
        ("fellowship/", "fellowship/", fellowship,
         "研修與訪問醫師｜林口長庚脊椎科",
         "Fellowship and Visiting Physicians | Linkou Spine Division",
         "國外醫師觀察學習與臨床研修申請說明。",
         "Observership and clinical fellowship information for visiting physicians."),
        ("gallery/", "gallery/", gallery,
         "活動剪影｜林口長庚脊椎科",
         "Gallery | Linkou Spine Division",
         "林口長庚脊椎科的國際交流與學術活動照片。",
         "Photographs of international exchange and academic events of the Linkou Spine Division."),
        ("fellowship/past/", "fellowship/past/", past,
         "歷年訪問醫師｜林口長庚脊椎科",
         "Past Fellows and Visiting Physicians | Linkou Spine Division",
         "林口長庚脊椎科歷年來訪醫師、訪問團與學術交流紀錄。",
         "Visiting physicians, delegations and academic exchanges at the Linkou Spine Division."),
        ("patients/", "patients/", patients,
         "病人專區｜林口長庚脊椎科",
         "For Patients | Linkou Spine Division",
         "就醫準備、醫病共同決策、就醫警訊與網路掛號。",
         "Preparing for care, shared decision-making, warning signs and online registration."),
        ("contact/", "contact/", contact,
         "聯絡與掛號｜林口長庚脊椎科",
         "Contact and Appointments | Linkou Spine Division",
         "林口長庚院區地址、交通與掛號。",
         "Address, directions and appointments at Linkou Chang Gung Memorial Hospital."),
    ]
    featured_render.configure_legacy(procedures)
    for slug, current, builder, zh_title, en_title, zh_desc, en_desc in pages:
        if slug == "fellowship/":
            # English-only page (Tim 2027-01-02): the Chinese URL redirects to English.
            write_en_redirect("fellowship/", "/en/fellowship/", "Fellowship and Visiting Physicians | Linkou Spine Division")
            write_page("en", slug, en_title, en_desc, builder("en"), current)
            continue
        write_page("zh", slug, zh_title, zh_desc, builder("zh"), current if slug else "")
        write_page("en", slug, en_title, en_desc, builder("en"), current if slug else "")

    for slug, current, builder, zh_title, en_title, zh_desc, en_desc in primer_render.pages():
        write_page("zh", slug, zh_title, zh_desc, builder("zh"), current)
    primer_render.write_redirects()

    for slug, current, builder, zh_title, en_title, zh_desc, en_desc in featured_render.pages(DOCTORS):
        write_page("zh", slug, zh_title, zh_desc, builder("zh"), current)
        write_page("en", slug, en_title, en_desc, builder("en"), current)

    featured_render.write_redirects()

    (ROOT / "404.html").write_text("""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Page not found</title>
  <link rel="icon" href="favicon.ico" sizes="any">
  <link rel="icon" href="favicon-32.png" type="image/png" sizes="32x32">
  <link rel="icon" href="favicon-16.png" type="image/png" sizes="16x16">
  <link rel="apple-touch-icon" href="apple-touch-icon.png">
  <link rel="stylesheet" href="css/site.css">
</head>
<body>
  <main id="content"><div class="wrap" style="padding:72px 0">
    <h1>Page not found</h1>
    <p><a href="en/">English home</a></p>
    <p><a href="./" lang="zh-Hant">中文首頁</a></p>
  </div></main>
</body>
</html>
""", encoding="utf-8")


if __name__ == "__main__":
    build()
