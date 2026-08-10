#!/usr/bin/env python3
"""PTE Core 模考 10B —— 整页长截图 → 逐题裁剪。

方法见 HANDOFF_逐题裁剪_SOP.md：
  · 水平边界 = 内容列 X=[400,1235]（本套实测，别照抄到下一套）
  · 上边界   = 题号 Y - TOP_PAD
  · 下边界   = 下一题题号 Y - TOP_PAD（本图最后一题用 compute_end：最后一处青色「评分详情」胶囊）
  · 右侧浮动按钮「预约老师分析」逐图检测后涂白（FLOAT）
  · 本套没有站点导航条压内容的情况（NAV 为空），但浮动按钮确实压住了内容 —— 见 README「已知缺口」
"""
import os
import re

import numpy as np
from PIL import Image

SRC = 'original_screenshots'
XL, XR, TOP_PAD = 400, 1235, 24

# (序号, 题型, 题库编号, 标题, 题号Y)  —— 跨图连续编号，标题已逐张肉眼核对
MANIFEST = {
    'speaking_0.jpeg': [
        (1, 'RA', '955', 'Scarce Land', 896),
        (2, 'RA', '958', 'Diverse Population', 1297),
        (3, 'RA', '960', 'Health Budget', 1725),
        (4, 'RA', '963', 'Fence', 2178),
        (5, 'RA', '660', 'Procrastination', 2580),
        (6, 'RA', '653', 'The Astrophysics Division', 3008),
        (7, 'RA', '768', 'Two-pronged Policy', 3434),
        (8, 'RS', '1271', '', 3888),
        (9, 'RS', '1264', '', 4327),
        (10, 'RS', '1260', '', 4767),
    ],
    'speaking_1.jpeg': [
        (11, 'RS', '1256', '', 899),
        (12, 'RS', '1254', '', 1338),
        (13, 'RS', '1250', '', 1778),
        (14, 'RS', '2277', '', 2217),
        (15, 'RS', '1249', '', 2656),
        (16, 'RS', '1252', '', 3096),
        (17, 'RS', '1259', '', 3535),
        (18, 'RS', '1263', '', 3975),
        (19, 'DI', '1153', 'Waste Management', 4414),
        (20, 'DI', '1151', 'Exam Scores', 5508),
    ],
    'speaking_2.jpeg': [
        (21, 'DI', '1142', 'Sneakers', 896),
        (22, 'RTS-C', '10', 'Addressing Pet Care', 1874),
        (23, 'RTS-C', '11', 'Addressing Shared Kitchen Hygiene', 2565),
        (24, 'RTS-C', '12', 'A Messy Gym', 3308),
        (25, 'ASQ', '1033', '', 4025),
        (26, 'ASQ', '2243', '', 4516),
        (27, 'ASQ', '2248', '', 5007),
        (28, 'ASQ', '1005', '', 5473),
        (29, 'ASQ', '1007', '', 5937),
        (30, 'ASQ', '1434', '', 6402),
    ],
    'writing_0.jpeg': [
        (1, 'SWT-C', '31', 'Lost City of Atlantis', 896),
        (2, 'SWT-C', '32', 'Fostering a Sense', 1526),
        (3, 'WE-C', '28', 'Community Reading', 2155),
        (4, 'WE-C', '4', 'Strategies to Stand Out in a Crowded Market', 3665),
    ],
    'reading_0.jpeg': [
        (1, 'FIB', '1155', 'Art', 896),
        (2, 'FIB', '1153', 'Anger', 1554),
        (3, 'FIB', '1152', 'Neurotechnology', 2341),
        (4, 'FIB', '1151', 'Video', 3050),
        (5, 'FIB', '1147', 'Artificial Intelligence', 3760),
        (6, 'MCM-R', '45', '', 4547),
        (7, 'MCM-R', '35', '', 5468),
        (8, 'RO', '335', 'Focus', 6310),
        (9, 'RO', '346', 'Early Stage Earth', 6873),
        (10, 'FIBDD', '1065', 'Traditional Education', 7462),
    ],
    'reading_1.jpeg': [
        (11, 'FIBDD', '1067', 'Video Games', 896),
        (12, 'FIBDD', '1055', 'Career Preparation', 1580),
        (13, 'FIBDD', '1058', 'Available Food', 2263),
        (14, 'FIBDD', '1054', 'Parenting', 2947),
        (15, 'MCS-R', '5', 'Graphic Design', 3657),
        (16, 'MCS-R', '41', 'Social Movements', 4526),
    ],
    'listening_0.jpeg': [
        (1, 'SST-C', '28', 'Animal Talk', 896),
        (2, 'MCM-L', '103', 'Music', 1272),
        (3, 'MCM-L', '15', 'Subway', 2307),
        (4, 'FIB-L', '273', 'Art', 3446),
        (5, 'FIB-L', '270', 'Industrial Revolution', 4028),
        (6, 'FIB-L', '69', 'National Museum', 4584),
        (7, 'SMW', '101', 'Wikipedia', 5243),
        (8, 'SMW', '103', 'Cognitive Therapy', 6253),
        (9, 'HIW', '296', 'Elephant', 7236),
        (10, 'HIW', '300', 'Pharmaceutical Companies', 8121),
    ],
    'listening_1.jpeg': [
        (11, 'WFD', '3257', '', 896),
        (12, 'WFD', '3256', '', 1323),
        (13, 'WFD', '3255', '', 1750),
        (14, 'WFD', '3252', '', 2177),
    ],
}

PREFIX = {'speaking': 'S', 'writing': 'W', 'reading': 'R', 'listening': 'L'}
OUTDIR = {'S': 'cropped_questions/speaking', 'W': 'cropped_questions/writing',
          'R': 'cropped_questions/reading', 'L': 'cropped_questions/listening'}

# 站点顶部导航条：本套逐图扫描确认没有压在题目内容上（见 README），故为空。
NAV = {}
# 右侧浮动按钮「预约老师分析」(y0, y1, x0, x1) —— 逐图检测，涂白
FLOAT = {
    'speaking_0.jpeg': [(920, 1001, 965, 1245)],
    'speaking_1.jpeg': [(920, 1001, 965, 1245)],
    'speaking_2.jpeg': [(920, 1001, 965, 1245)],
    'writing_0.jpeg':  [(920, 1000, 965, 1245)],
    'reading_0.jpeg':  [(1190, 1269, 965, 1245)],
    'reading_1.jpeg':  [(920, 1001, 965, 1245)],
    'listening_0.jpeg': [(1055, 1135, 965, 1245)],
    'listening_1.jpeg': [(920, 1001, 965, 1245)],
}


def load(fn):
    a = np.asarray(Image.open(os.path.join(SRC, fn)).convert('RGB')).copy()
    for y0, y1 in NAV.get(fn, []):
        a[y0:y1, XL:XR] = 255
    for y0, y1, x0, x1 in FLOAT.get(fn, []):
        a[y0:y1, x0:x1] = 255
    return a


def compute_end(a, start):
    """本图最后一题的下边界：页脚之前最后一处青色「评分详情」胶囊 + 留白。"""
    H = a.shape[0]
    sub = a[start:H].astype(int)
    R, G, B = sub[:, :, 0], sub[:, :, 1], sub[:, :, 2]
    dark = (sub.max(axis=2) < 90).mean(axis=1)
    n, win = len(dark), 40
    cs = np.cumsum(np.insert(dark, 0, 0.0))
    footer = n
    for i in range(n - win):                      # 必须「持续变暗」才算页脚（SOP §6.9）
        if dark[i] > 0.4 and (cs[i + win] - cs[i]) / win > 0.4:
            footer = i
            break
    teal = (G - R > 40) & (G > 150) & (B > 150) & (R < 225)
    z = teal[:footer, XL:XL + 160].sum(axis=1)
    rows = np.where(z > 5)[0]
    return start + (int(rows[-1]) + 38 if len(rows) else footer - 30)


def san(s):
    return re.sub(r'[^A-Za-z0-9-]+', '_', s).strip('_')


def main():
    made = []
    for fn, items in MANIFEST.items():
        section = fn.split('_')[0]
        pre = PREFIX[section]
        out = OUTDIR[pre]
        os.makedirs(out, exist_ok=True)
        a = load(fn)
        im = Image.fromarray(a)
        for i, (num, typ, qid, title, top) in enumerate(items):
            ct = max(0, top - TOP_PAD)
            cb = items[i + 1][4] - TOP_PAD + 2 if i + 1 < len(items) else compute_end(a, top)
            name = '_'.join([f'{pre}{num:02d}', typ, qid] + ([san(title)] if title else [])) + '.png'
            im.crop((XL, ct, XR, cb)).save(os.path.join(out, name))
            made.append((os.path.join(out, name), cb - ct))
    for p, h in made:
        print(f'{h:5d}px  {p}')
    print(f'\n共 {len(made)} 张')


if __name__ == '__main__':
    main()
