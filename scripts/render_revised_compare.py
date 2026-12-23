# -*- coding: utf-8 -*-
"""v1.3.0 两张前后对比图。

一：原版 → 修复版（姿态与字面）
二：修复版 → 修复韩文版（补入 한글）
延续宣纸、墨色与朱砂小印；四边 9% 安全区逐像素核过。
"""
import json
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

R = Path('/data/workspace')
ORIG = R / '_tinglu/TingLuWenKai-Regular.ttf'
LIGHT0 = R / '_tinglu/TingLuWenKai-Light.ttf'
FIX = R / '_tinglu_fix/TingLuWenKai-Regular.ttf'
FIXL = R / '_tinglu_fix/TingLuWenKai-Light.ttf'
NEW = R / '_tinglu_revised_hangul/fonts/TingLuWenKai-Revised-Hangul-Regular.ttf'
NEWL = R / '_tinglu_revised_hangul/fonts/TingLuWenKai-Revised-Hangul-Light.ttf'
OUT = R / '_tinglu_revised_hangul/specimens'
OUT.mkdir(parents=True, exist_ok=True)

S = 2
PAPER = '#F3EAD7'; INK = '#1E1A16'; NOTE = '#5E5446'
CINNABAR = '#B83222'; RULE = '#D9CBB4'

def px(v): return int(round(v * S))
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def fo(p, sz): return ImageFont.truetype(str(p), px(sz), layout_engine=ImageFont.Layout.RAQM)

def paper(w, h, seed=7):
    im = Image.new('RGB', (px(w), px(h)), rgb(PAPER))
    rnd = random.Random(seed); d = ImageDraw.Draw(im)
    for _ in range(int(w * h * 0.02)):
        x, y = rnd.randrange(px(w)), rnd.randrange(px(h))
        v = rnd.choice((-2, 2, 3))
        d.point((x, y), fill=tuple(max(0, min(255, q + v)) for q in rgb(PAPER)))
    return im

def safety(path):
    a = np.asarray(Image.open(path).convert('RGB')).astype(int)
    diff = np.abs(a - np.array(rgb(PAPER))).sum(axis=2) > 24
    h, w = diff.shape; m = int(min(h, w) * 0.09)
    return [int(x.sum()) for x in (diff[:m,:], diff[-m:,:], diff[:,:m], diff[:,-m:])]

def head(d, W, title, subtitle, meta):
    L = W * 0.09
    y = W * 0.09
    d.text((px(L), px(y)), title, font=fo(NEW, 52), fill=rgb(INK), anchor='lt'); y += 72
    d.text((px(L), px(y)), subtitle, font=fo(NEW, 20), fill=rgb(INK), anchor='lt'); y += 36
    d.text((px(L), px(y)), meta, font=fo(NEW, 13), fill=rgb(NOTE), anchor='lt'); y += 30
    d.line((px(L), px(y), px(W * 0.895), px(y)), fill=rgb(RULE), width=px(2))
    return y + 24

def band(d, W, y, label, font, lines, h=250, size=34, color=INK):
    L, Rt = W * 0.09, W * 0.895
    d.rectangle((px(L), px(y), px(Rt), px(y + h)), outline=rgb(RULE), width=px(2))
    d.text((px(L + 18), px(y + 12)), label, font=fo(NEW, 16), fill=rgb(color), anchor='lt')
    yy = y + 46
    for line in lines:
        d.text((px(L + 22), px(yy)), line, font=fo(font, size), fill=rgb(INK), anchor='lt')
        yy += size + 28
    return y + h + 18

def foot(d, W, y, text):
    L = W * 0.09
    d.line((px(L), px(y), px(W * 0.895), px(y)), fill=rgb(RULE), width=px(2))
    d.text((px(L), px(y + 14)), text, font=fo(NEW, 13), fill=rgb(NOTE), anchor='lt')


def revised_compare():
    W, H = 1000, 1560
    im = paper(W, H, seed=41); d = ImageDraw.Draw(im)
    L, Rt = W * 0.09, W * 0.895
    y = head(d, W, '前后 · 姿态与字面',
             '同一副骨架，换一种站姿。',
             'v1.3.0  ·  原版 TingLuWenKai  →  修复版  ·  UPM 1000  ·  全角步进 1000 → 955')

    y = band(d, W, y, '前 / Original', ORIG,
             ['春江潮水连海平', '永字八法 笔墨纸砚', '国风雅韵 山水田园  ABCD 2026'], h=250)
    y = band(d, W, y, '后 / Revised', FIX,
             ['春江潮水连海平', '永字八法 笔墨纸砚', '国风雅韵 山水田园  ABCD 2026'], h=250, color=CINNABAR)

    # 单字放大：左灰右黑
    y = band(d, W, y, '单字放大  /  左原版（灰）  右修复版（黑）', NEW, [], h=300)
    pairs = [('永', '永'), ('楷', '楷'), ('风', '风'), ('鹭', '鹭')]
    for i, (a, bb) in enumerate(pairs):
        x = L + 22 + i * 195
        d.text((px(x), px(y - 288)), a, font=fo(ORIG, 78), fill=rgb('#AAA08C'), anchor='lt')
        d.text((px(x + 84), px(y - 288)), bb, font=fo(FIX, 78), fill=rgb(INK), anchor='lt')
        d.text((px(x), px(y - 190)), '%s  原 / 改' % a, font=fo(NEW, 13), fill=rgb(NOTE), anchor='lt')
    d.text((px(L + 22), px(y - 56)), '中宫收紧 · 横画上斜 · 轻微右倾 · 字面收窄，笔画细节未重绘',
           font=fo(NEW, 14), fill=rgb(CINNABAR), anchor='lt')

    # 两字重
    y = band(d, W, y, '两档字重  /  Light 300 与 Regular 400', NEW, [], h=210)
    for i, (f, lab) in enumerate(((FIXL, 'Light / 轻'), (FIX, 'Regular / 常规'))):
        yy = y - 170 + i * 90
        d.text((px(L + 22), px(yy)), lab, font=fo(NEW, 14), fill=rgb(NOTE), anchor='lt')
        d.text((px(L + 22), px(yy + 24)), '汀鹭文楷 2026  字样展示', font=fo(f, 34), fill=rgb(INK), anchor='lt')

    foot(d, W, y + 4, '修复版补齐元数据、特性与竖排度量；剥离失效 hinting 指令，另附 WOFF2 供 Web 使用。')
    p = OUT / 'specimen-revised-compare.png'
    im.save(p)
    return p


def hangul_before_after():
    W, H = 1000, 1560
    im = paper(W, H, seed=59); d = ImageDraw.Draw(im)
    L, Rt = W * 0.09, W * 0.895
    y = head(d, W, '前后 · 한글 进门',
             '同一行字，多的正是那一整段谚文。',
             'v1.3.0  ·  修复版  →  修复韩文版  ·  全角步进 955  ·  11,266 个韩文码位')

    y = band(d, W, y, '前 / 未收谚文', FIX,
             ['鱼翻藻鉴，鹭点烟汀。', '沙洲之上，白鹭点点', '春江潮水连海平  ABCD 2026'], h=250)
    y = band(d, W, y, '后 / 楷书韩文补全版', NEW,
             ['鱼翻藻鉴，鹭点烟汀。', '맑은 물에 고기 뛰고  ·  안녕하세요',
              '沙洲之上，白鹭点点  ·  한글  ·  가나다'], h=250, color=CINNABAR)

    # 大字对照
    y = band(d, W, y, '한글 放大  /  硬笔楷书，同一支笔', NEW, [], h=290)
    d.text((px(L + 22), px(y - 242)), '한', font=fo(NEW, 190), fill=rgb(INK), anchor='lt')
    d.text((px(L + 260), px(y - 242)), '글', font=fo(NEW, 190), fill=rgb(INK), anchor='lt')
    d.text((px(L + 500), px(y - 242)), '鹭', font=fo(NEW, 190), fill=rgb(INK), anchor='lt')
    for x, lab in ((L + 22, '谚文音节'), (L + 260, '谚文音节'), (L + 500, '楷体汉字')):
        d.text((px(x), px(y - 42)), lab, font=fo(NEW, 14), fill=rgb(NOTE), anchor='lt')
    d.text((px(L + 22), px(y - 42)), '字面中心同落 (498, 379)，姿态变换与中文一致',
           font=fo(NEW, 14), fill=rgb(CINNABAR), anchor='lt')

    # 两字重与反白
    y = band(d, W, y, '两档字重  /  Light 300 与 Regular 400', NEW, [], h=210)
    for i, (f, lab) in enumerate(((NEWL, 'Light / 轻'), (NEW, 'Regular / 常规'))):
        yy = y - 170 + i * 90
        d.text((px(L + 22), px(yy)), lab, font=fo(NEW, 14), fill=rgb(NOTE), anchor='lt')
        d.text((px(L + 22), px(yy + 24)), '한글  鱼翻藻鉴  안녕하세요', font=fo(f, 34), fill=rgb(INK), anchor='lt')

    foot(d, W, y + 4, '谚文取自 LXGW WenKai KR，Regular 与 Light 各配同名字重；原有汉字、西文与特性逐项未动。')
    p = OUT / 'specimen-hangul-before-after.png'
    im.save(p)
    return p


def main():
    paths = [revised_compare(), hangul_before_after()]
    report = {'images': {p.name: list(Image.open(p).size) for p in paths},
              'safe_edges': {p.name: safety(p) for p in paths},
              'fonts': [NEW.name, NEWL.name]}
    (OUT / '对比图自检.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
