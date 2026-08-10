#!/usr/bin/env python3
"""把「AI 评分详情」弹窗截图里的白色弹窗裁出来（去掉灰色蒙层 / 站点导航条）。

本套蒙层是纯灰 RGB(137,137,137)，弹窗是纯白圆角卡片 —— 用两阶段投影法
（先整行定上下，再在该行范围内定左右），不要用连通域（水印会把区域连起来）。
"""
import os
import sys

import numpy as np
from PIL import Image

TOP_SKIP = 86           # 站点顶部导航条不在蒙层之下，先跳过


def largest_run(mask, gap=6):
    idx = np.where(mask)[0]
    if len(idx) == 0:
        return None
    runs = []
    s = p = idx[0]
    for v in idx[1:]:
        if v - p > gap:
            runs.append((s, p))
            s = v
        p = v
    runs.append((s, p))
    runs.sort(key=lambda r: r[1] - r[0])
    return runs[-1]


def modal_bbox(a):
    H, W, _ = a.shape
    sub = a[TOP_SKIP:]
    # 蒙层灰参考色：左右各 15px 窄条、多个高度采样取中位数
    samples = []
    for y in [int(sub.shape[0] * f) for f in (0.2, 0.4, 0.6, 0.8)]:
        samples.append(sub[y, 0:15].reshape(-1, 3))
        samples.append(sub[y, W - 15:W].reshape(-1, 3))
    bg = np.median(np.concatenate(samples, 0).astype(int), axis=0)
    is_bg = (np.abs(sub.astype(int) - bg).max(axis=2) < 22)
    top, bottom = largest_run(is_bg.mean(axis=1) < 0.5)
    band = is_bg[top:bottom + 1]
    left, right = largest_run(band.mean(axis=0) < 0.5)
    top += TOP_SKIP
    bottom += TOP_SKIP
    # 弹窗比视口高时会被截断：顶部贴着 TOP_SKIP 说明它一直延伸到图片最上沿
    if top <= TOP_SKIP + 3:
        top = 0
    return int(left), int(top), int(right), int(bottom)


def crop(path, out, pad=4):
    im = Image.open(path).convert('RGB')
    a = np.asarray(im)
    l, t, r, b = modal_bbox(a)
    l = max(0, l - pad); t = max(0, t - pad)
    r = min(a.shape[1], r + pad); b = min(a.shape[0], b + pad)
    im.crop((l, t, r, b)).save(out)
    return (l, t, r, b)


if __name__ == '__main__':
    for p in sys.argv[1:]:
        print(p, crop(p, os.path.join('/tmp/claude-0/-home-user-PTE-10-0809/'
                                      'a4a64f04-410a-51cd-9b5e-b9af0cdf80c3/scratchpad/view',
                                      'modal_' + os.path.basename(p))))
