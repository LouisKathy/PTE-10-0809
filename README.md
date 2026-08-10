# PTE Core 模考 10B —— 逐题裁剪 + 错题与详解整理卷

本仓库把 **APEUni / 猩际【VIP 模考】PTE Core 模考 10B**（提交时间 2026-08-05 06:27，总分 **64**）
的「答案 & 评分详情」整页长截图，**先逐题裁剪成单张 PNG**，再**逐题人工誊录、重新排版**成可读可打印的
**错题与详解 · 整理卷 PDF**。

This repo takes the full-page "answers & scoring details" screenshots of one **PTE Core mock exam (10B)**,
**slices them into one image per question** (each with its answer/score), then **transcribes and re-typesets**
every question into a clean, printable **mistake-and-explanation PDF**.

| | Listening 听力 | Reading 阅读 | Speaking 口语 | Writing 写作 | **Overall 总分** |
|---|---|---|---|---|---|
| 得分 | 57 | 65 | 54 | 80 | **64** |
| 题量 | 14 | 16 | 30 | 4 | **64 题** |

---

## 📦 成品在哪 / Where are the deliverables

```
整理卷/
├─ PTE模考10B_总整理卷.pdf      ★【合订本】42 页（封面 + 目录 + 听·说·读·写）
├─ PTE模考10B_听力_整理卷.pdf   ★ 11 页
├─ PTE模考10B_口语_整理卷.pdf   ★ 15 页（含 3 张 DI 配图）
├─ PTE模考10B_阅读_整理卷.pdf   ★ 11 页
├─ PTE模考10B_写作_整理卷.pdf   ★  7 页
├─ 听力/ 阅读/ 写作/            版本存档（000_… 的 .tex + .pdf）
├─ 口语/000_…口语_整理卷/       版本存档（含 img/，自包含可移植）
└─ 总整理卷/                    合订本存档（.tex + img/）
```

> `整理卷/` 根目录只放最终成品 PDF；子文件夹是版本存档（每个 part 各自从 `000` 起编号，旧版只读永不改）。

## 📁 目录结构 / Folder structure

```
original_screenshots/           原始素材（只读，未改动）
    listening_0/1.jpeg          听力长截图 2 张（1335×9717 / 1335×3417）
    reading_0/1.jpeg            阅读长截图 2 张
    speaking_0/1/2.jpeg         口语长截图 3 张
    writing_0.jpeg              写作长截图 1 张
    listening_2.png             SST 的「AI 评分」弹窗截图
    speaking_3..26.png          口语 RA/RS/DI/RTS 的「AI 评分」弹窗截图（24 张）
    writing_1..4.png            写作 SWT/WE 的「AI 评分」弹窗截图（4 张）
    PTE_Core_Complete_Screenshots-1.zip   用户原始压缩包（原封不动）

cropped_questions/              逐题裁剪成品（第一阶段产物）
    listening/  L01–L14 + L01b                     = 15 张
    reading/    R01–R16                            = 16 张
    speaking/   S01–S30 + S01b–S24b                = 54 张
    writing/    W01–W04 + W01b–W04b                =  8 张
                                                   合计 93 张

build/                          可重新生成的工具与工作台
    detect_headers.py           OCR 定位每题题号 Y
    crop_all.py                 长图 → 逐题裁剪（含 MANIFEST / 浮动按钮涂白）
    crop_modals.py              弹窗截图 → 裁出白色弹窗（两阶段投影法）
    make_popups.py              弹窗 → 按 #题库编号 挂到对应题目，输出 xxb 文件
    contact_sheet.py            质检用 contact sheet
    pngcrop.py / zoom.py        读小字用的放大裁剪工具
    flatten.py / flatten_all.py 出版本 / 出合订本
    paper/                      排版工作台（ptestyle.sty + cover.tex + sec_<part>_body.tex）

交接文档/                       制作流程与交接说明（做下一套照着做）
HANDOFF_逐题裁剪_SOP.md         第一阶段（长图 → 逐题裁剪）的完整 SOP
```

**命名规则 / Naming:** `前缀+序号[b]_题型_题库编号[_标题].png`
`L`=Listening、`R`=Reading、`S`=Speaking、`W`=Writing；序号两位补零、跨图连续；
`b` 后缀 = 该题的「AI 评分详情」弹窗，紧跟主图（如 `S19_DI_1153_Waste_Management.png` +
`S19b_DI_1153_Waste_Management.png`）。

---

## 🎧 Listening（听力，14 题，57/90）

| # | 题型 | 编号 | 标题 | 得分 | 备注 |
|---|---|---|---|---|---|
| 01 | SST (C) | 28 | Animal Talk | 8.7/10 | + `L01b` AI 评分弹窗 |
| 02 | MCM-L | 103 | Music | 0/2 | |
| 03 | MCM-L | 15 | Subway | 0/2 | |
| 04 | FIB-L | 273 | Art | 5/5 | |
| 05 | FIB-L | 270 | Industrial Revolution | 4/5 | |
| 06 | FIB-L | 69 | National Museum | 1/8 | |
| 07 | SMW | 101 | Wikipedia | 0/1 | |
| 08 | SMW | 103 | Cognitive Therapy | 0/1 | |
| 09 | HIW | 296 | Elephant | 2/7 | |
| 10 | HIW | 300 | Pharmaceutical Companies | 6/6 | |
| 11 | WFD | 3257 | — | 9/12 | |
| 12 | WFD | 3256 | — | 8/10 | |
| 13 | WFD | 3255 | — | 5/10 | |
| 14 | WFD | 3252 | — | 7/11 | |

## 📖 Reading（阅读，16 题，65/90）

| # | 题型 | 编号 | 标题 | 得分 |
|---|---|---|---|---|
| 01 | FIB (R&W) | 1155 | Art | 4/4 |
| 02 | FIB (R&W) | 1153 | Anger | 4/5 |
| 03 | FIB (R&W) | 1152 | Neurotechnology | 3/4 |
| 04 | FIB (R&W) | 1151 | Video | 5/5 |
| 05 | FIB (R&W) | 1147 | Artificial Intelligence | 4/5 |
| 06 | MCM-R | 45 | — | 1/2 |
| 07 | MCM-R | 35 | — | 1/2 |
| 08 | RO | 335 | Focus | 3/3 |
| 09 | RO | 346 | Early Stage Earth | 4/4 |
| 10 | FIBD&D | 1065 | Traditional Education | 2/3 |
| 11 | FIBD&D | 1067 | Video Games | 3/4 |
| 12 | FIBD&D | 1055 | Career Preparation | 4/4 |
| 13 | FIBD&D | 1058 | Available Food | 4/4 |
| 14 | FIBD&D | 1054 | Parenting | 2/4 |
| 15 | MCS-R | 5 | Graphic Design | 0/1 |
| 16 | MCS-R | 41 | Social Movements | 0/1 |

## 🗣️ Speaking（口语，30 题，54/90）

| # | 题型 | 编号 | 标题 | 得分 | 弹窗 |
|---|---|---|---|---|---|
| 01 | RA | 955 | Scarce Land | 42/90 | ✅ S01b |
| 02 | RA | 958 | Diverse Population | 44/90 | ✅ S02b |
| 03 | RA | 960 | Health Budget | 23/90 | ✅ S03b |
| 04 | RA | 963 | Fence | 34/90 | ✅ S04b |
| 05 | RA | 660 | Procrastination | 21/90 | ✅ S05b |
| 06 | RA | 653 | The Astrophysics Division | 30/90 | ✅ S06b |
| 07 | RA | 768 | Two-pronged Policy | 29/90 | ✅ S07b |
| 08 | RS | 1271 | — | 64/90 | ✅ S08b |
| 09 | RS | 1264 | — | 68/90 | ✅ S09b |
| 10 | RS | 1260 | — | 13/90 | ✅ S10b |
| 11 | RS | 1256 | — | 60/90 | ✅ S11b |
| 12 | RS | 1254 | — | 73/90 | ✅ S12b |
| 13 | RS | 1250 | — | 50/90 | ✅ S13b |
| 14 | RS | 2277 | — | 67/90 | ✅ S14b |
| 15 | RS | 1249 | — | 51/90 | ✅ S15b |
| 16 | RS | 1252 | — | 47/90 | ✅ S16b |
| 17 | RS | 1259 | — | 37/90 | ✅ S17b |
| 18 | RS | 1263 | — | 61/90 | ✅ S18b |
| 19 | DI | 1153 | Waste Management（饼图） | 77/90 | ✅ S19b |
| 20 | DI | 1151 | Exam Scores（折线图） | 70/90 | ✅ S20b |
| 21 | DI | 1142 | Sneakers（柱状图） | 75/90 | ✅ S21b |
| 22 | RTS (C) | 10 | Addressing Pet Care | 58/90 | ✅ S22b |
| 23 | RTS (C) | 11 | Addressing Shared Kitchen Hygiene | 61/90 | ✅ S23b |
| 24 | RTS (C) | 12 | A Messy Gym | 73/90 | ✅ S24b |
| 25 | ASQ | 1033 | — | 0/1 | — |
| 26 | ASQ | 2243 | — | 0/1 | — |
| 27 | ASQ | 2248 | — | 0/1 | — |
| 28 | ASQ | 1005 | — | 1/1 | — |
| 29 | ASQ | 1007 | — | 1/1 | — |
| 30 | ASQ | 1434 | — | 0/1 | — |

> ASQ 是对/错简单判分，平台没有单独的「AI 评分详情」弹窗，主截图已完整显示，无需补图。

## ✍️ Writing（写作，4 题，80/90）

| # | 题型 | 编号 | 标题 | 得分 | 弹窗 |
|---|---|---|---|---|---|
| 01 | SWT (C) | 31 | Lost City of Atlantis | 8/8 | ✅ W01b |
| 02 | SWT (C) | 32 | Fostering a Sense | 7.5/8 | ✅ W02b |
| 03 | WE (C) | 28 | Community Reading | 15/15 | ✅ W03b |
| 04 | WE (C) | 4 | Strategies to Stand Out in a Crowded Market | 14.6/15 | ✅ W04b |

> `(C)` 是平台自己标的，表示该题按 **PTE Core** 版本的题型/评分规则出题。

---

## ✅ 完整性核查 / Completeness check

- **64 道题全部裁剪完成**：听力 14 + 阅读 16 + 口语 30 + 写作 4；每部分序号 01…N 连续，无缺号无重复（脚本核对）。
- **29 张 AI 评分弹窗**（听力 1 + 口语 24 + 写作 4）全部裁出并挂到对应题目；口语 24 张\
  **逐张 OCR 弹窗左上角 `#题库编号`** 与主图标题比对确认，写作/听力 5 张是「AI 评分」无编号版式，**逐张读正文内容确认**。
- **翻页条已核对**：听力/阅读各 2 页（第 2 页是末页）、口语 3 页（第 3 页是末页）、写作 1 页 —— **本套没有漏截的分页**。
- **站点顶部导航条**：对 8 张长图逐张扫描左右边距，所有命中都落在题 1 之前的页头区或末题评分行之后的页脚区，
  **本套没有导航条压住题目内容的情况**（已排查，无）。
- 生成 contact sheet 逐张目检了每张裁剪图的上下边界（无切标题、无混入下一题、无页脚/翻页条残留）。

## ⚠️ 已知缺口 / Known gaps —— **已全部补齐，当前无缺口**

平台右侧那个**橙色浮动按钮「预约老师分析」**在每张长截图里出现一次（位置随截图时的滚动位置变化），
**是不透明的**，压住了下面 4 处的少量正文。全部已经补回：

| 位置 | 被压住的内容 | 补回方式 |
|---|---|---|
| 听力 L01（SST #28） | 「你的答案」那行的行尾 | ✅ 从本题 AI 评分弹窗 `L01b` 复原（卷内写明出处） |
| 口语 S01（RA #955） | 朗读原文第 1–2 行的行尾 | ✅ 从本题 AI 评分弹窗 `S01b` 的朗读原文复原 |
| 阅读 R11（FIBD&D #1067） | 正文第 1 行末 `and repetitive sounds of the past.`、第 2 行末 `ng visuals that` | ✅ **用户重新截图补齐**（`整理卷/阅读/001`） |
| 写作 W01（SWT (C) #31） | 原文第 2 行末 `e waves, has remained an` | ✅ **用户重新截图补齐**（`整理卷/写作/001`）；第 1 行另可由「你的作答」逐字摘抄原文互相印证 |

其余被浮动按钮压到的位置（阅读 R01 的 Choices 区、口语 S11/S21、听力 L11）经逐张核对，
**压在空白处，没有吞掉任何文字或图形**。

> 注：`cropped_questions/reading/R11…png` 与 `cropped_questions/writing/W01…png` 这两张**裁剪图**里
> 仍是浮动按钮涂白后的版本（补截图是用户直接给的、没有进仓库）；**整理卷 PDF 里的文字已经是完整的**。

**平台本身没给的**（不是截图问题）：听力 L01 SST 的**录音原文**平台未展开，卷内标红写明缺失，未臆造。

另外两处**截图本身的边界**（不影响判分，仅记录）：
- 口语 RA 的几张弹窗（`S01b` `S03b`–`S07b`）**底部被浏览器视口截断**，弹窗最下方的「口语能力分析」尾部与按钮行没截全。
- 写作 `W03b` `W04b` 的弹窗**顶部**只截到评分表表头（「AI 评分」标题行滚出视口）、**底部**也贴到视口边缘 ——
  但七项评分与批改内容都完整可见，不影响誊录。

**如果需要补全 R11 / W01 那两处**，请到平台点「查看原题」重新截一张（注意先把右侧浮动按钮划走）。

---

## 🛠️ 复现方式 / How to reproduce

```bash
pip install Pillow numpy
apt-get install -y tesseract-ocr texlive-xetex texlive-latex-recommended \
  texlive-latex-extra texlive-plain-generic texlive-lang-chinese \
  fonts-noto-cjk fonts-texgyre poppler-utils

python3 build/detect_headers.py original_screenshots/listening_0.jpeg   # ① OCR 定位题号
python3 build/crop_all.py                                                # ② 长图 → 逐题裁剪
PYTHONPATH=build python3 build/make_popups.py                            # ③ 弹窗 → xxb 文件
python3 build/contact_sheet.py                                           # ④ 质检
cd build/paper && xelatex preview_listening.tex                          # ⑤ 排版预览
python3 build/flatten.py listening 听力 10B 000                          # ⑥ 出版本
python3 build/flatten_all.py 10B                                         # ⑦ 出合订本
```

细节见 [`HANDOFF_逐题裁剪_SOP.md`](HANDOFF_逐题裁剪_SOP.md)（裁剪阶段）与
[`交接文档/`](交接文档/)（排版阶段）。

## 📌 三条铁律

1. **截图没有文字层 → 一切靠眼睛读**，人工逐字誊录。
2. **忠于原图、复刻颜色**；与原图有出入以原图为准。
3. **绝不脑补**：图里看不到的内容一律标注为「已知缺口」，不用记忆/训练数据去补。
