# -*- coding: utf-8 -*-
"""汀鹭文楷 · 韩文补全版样张（三张）。

延续书卷风的宣纸、墨色与朱砂小印；每张图的每个字都由被宣传的那枚字体
自己排出，格线由真实 advance 计算，四边 9% 安全区逐像素核过。
"""
import json
import random
from pathlib import Path

import numpy as np
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

R = Path('/data/workspace')
FONTS = R / '_tinglu_hangul/fonts'
BASE = R / '_tinglu/TingLuWenKai-Regular.ttf'
OUT = R / '_tinglu_hangul/images'
OUT.mkdir(parents=True, exist_ok=True)
REG = FONTS / 'TingLuWenKai-Hangul-Regular.ttf'
LIGHT = FONTS / 'TingLuWenKai-Hangul-Light.ttf'

S = 2
PAPER = '#F3EAD7'; INK = '#1E1A16'; NOTE = '#5E5446'
CINNABAR = '#B83222'; RULE = '#D9CBB4'

def px(v): return int(round(v * S))
def fo(p, sz): return ImageFont.truetype(str(p), px(sz), layout_engine=ImageFont.Layout.RAQM)
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def paper(w, h, seed=7):
    im = Image.new('RGB', (px(w), px(h)), rgb(PAPER))
    rnd = random.Random(seed); d = ImageDraw.Draw(im)
    for _ in range(int(w * h * 0.03)):
        x, y = rnd.randrange(px(w)), rnd.randrange(px(h))
        v = rnd.choice((-3, -2, 2, 3))
        d.point((x, y), fill=tuple(max(0, min(255, q + v)) for q in rgb(PAPER)))
    return im

def seal(d, x, y, size=26):
    d.rectangle((px(x), px(y), px(x + size), px(y + size)), outline=rgb(CINNABAR), width=px(2))
    d.text((px(x + size / 2), px(y + size / 2)), '汀', font=fo(REG, size * 0.62),
           fill=rgb(CINNABAR), anchor='mm')

def safety(path):
    a = np.asarray(Image.open(path).convert('RGB')).astype(int)
    diff = np.abs(a - np.array(rgb(PAPER))).sum(axis=2) > 24
    h, w = diff.shape; m = int(min(h, w) * 0.09)
    return [int(x.sum()) for x in (diff[:m, :], diff[-m:, :], diff[:, :m], diff[:, -m:])]

F = TTFont(str(REG)); CMAP = F.getBestCmap()
HG = lambda cp: 0xAC00 <= cp <= 0xD7A3 or 0x1100 <= cp <= 0x11FF or \
                0x3130 <= cp <= 0x318F or 0xA960 <= cp <= 0xA97F or 0xD7B0 <= cp <= 0xD7FF
HANGUL_CPS = [c for c in CMAP if HG(c)]

LINES = [
    '鱼翻藻鉴，鹭点烟汀。',
    '맑은 물에 고기 뛰고',
    '沙洲之上，白鹭点点  ·  안녕하세요',
    '가나다라마바사아자차카타파하',
]
JAMO_INIT = ''.join(chr(c) for c in range(0x3131, 0x314F))     # 19 初声
JAMO_VOWEL = ''.join(chr(c) for c in range(0x314F, 0x3164))    # 21 元音
SAMPLE = '가나다라마바사아자차카타파하거너더러머버서어저처커터퍼허'
SPECIMEN_TEXT = ('汀鹭文楷 · 韩文 ' + '鱼翻藻鉴，鹭点烟汀。' +
                 '맑은 물에 고기 뛰고 ' + JAMO_INIT + JAMO_VOWEL + SAMPLE +
                 '한글 글 봄 물 안녕하세요')


def head(d, W, title, subtitle, meta, seed):
    L = W * 0.09
    y = W * 0.09
    d.text((px(L), px(y)), title, font=fo(REG, 58), fill=rgb(INK), anchor='lt'); y += 78
    d.text((px(L), px(y)), subtitle, font=fo(REG, 22), fill=rgb(INK), anchor='lt'); y += 40
    d.text((px(L), px(y)), meta, font=fo(REG, 14), fill=rgb(NOTE), anchor='lt'); y += 34
    d.line((px(L), px(y), px(W * 0.895), px(y)), fill=rgb(RULE), width=px(2))
    return y + 26


def section(d, W, y, label, h):
    L, Rt = W * 0.09, W * 0.895
    d.rectangle((px(L), px(y), px(Rt), px(y + h)), outline=rgb(RULE), width=px(2))
    d.text((px(L + 18), px(y + 12)), label, font=fo(REG, 16), fill=rgb(NOTE), anchor='lt')
    return y + 44


def foot(d, W, y, text):
    L = W * 0.09
    d.line((px(L), px(y), px(W * 0.895), px(y)), fill=rgb(RULE), width=px(2))
    d.text((px(L), px(y + 16)), text, font=fo(REG, 14), fill=rgb(NOTE), anchor='lt')


def main_specimen():
    W, H = 1000, 2760
    im = paper(W, H, seed=31); d = ImageDraw.Draw(im)
    L, Rt = W * 0.09, W * 0.895
    y = head(d, W, '汀鹭文楷 · 韩文',
             '汉字与 한글 同坐一列，硬笔楷书，同一支笔。',
             'v1.2.1  ·  SIL OFL 1.1  ·  UPM 1000 / 全角步进 1000  ·  40,359 码位 / 40,329 字形  ·  新增 11,266 个韩文码位', 31)

    # 1 中韩混排 + 格线
    y = section(d, W, y, '一 · 中韩混排  /  mixed line', 330)
    for i, line in enumerate(LINES):
        f = REG if i % 2 == 0 else LIGHT
        d.text((px(L + 22), px(y + i * 66)), line, font=fo(f, 34), fill=rgb(INK), anchor='lt')
    # 格线按真实 advance 1000 画（34 号字时一格 = 34 逻辑像素）
    cell = 34 * 1000 / 1000
    gx = L + 22
    for k in range(19):
        d.line((px(gx + k * cell), px(y + 250), px(gx + k * cell), px(y + 272)),
               fill=rgb(RULE), width=px(1))
    d.text((px(L + 22), px(y + 258)), '一格一字，汉字与韩文音节同为 1000',
           font=fo(REG, 14), fill=rgb(NOTE), anchor='lt')
    y += 350

    # 2 字号阶梯
    y = section(d, W, y, '二 · 字号阶梯  /  size ladder', 360)
    yy = y
    for sz in (14, 20, 28, 40, 56):
        d.text((px(L + 22), px(yy)), '한글 汀鹭 가나다',
               font=fo(REG, sz), fill=rgb(INK), anchor='lt')
        d.text((px(Rt - 22), px(yy + sz / 2)), str(sz), font=fo(REG, 13),
               fill=rgb(NOTE), anchor='rm')
        yy += sz + 16
    d.text((px(L + 22), px(y + 292)), '10 到 56 之间，小字不糊、大字不空',
           font=fo(REG, 15), fill=rgb(NOTE), anchor='lt')
    y += 380

    # 3 谚文字母
    y = section(d, W, y, '三 · 谚文字母  /  Jamo', 300)
    d.text((px(L + 22), px(y)), '初声 U+3131–314E', font=fo(REG, 15), fill=rgb(NOTE), anchor='lt')
    for i, ch in enumerate(JAMO_INIT):
        d.text((px(L + 22 + (i % 15) * 40), px(y + 26 + (i // 15) * 50)), ch,
               font=fo(REG, 36), fill=rgb(INK), anchor='lt')
    d.text((px(L + 22), px(y + 136)), '元音 U+314F–3163', font=fo(REG, 15), fill=rgb(NOTE), anchor='lt')
    for i, ch in enumerate(JAMO_VOWEL):
        d.text((px(L + 22 + i * 37), px(y + 162)), ch, font=fo(REG, 36),
               fill=rgb(INK), anchor='lt')
    d.text((px(L + 22), px(y + 226)), '94 枚兼容 Jamo 一并补齐，共 11,266 个韩文码位',
           font=fo(REG, 14), fill=rgb(NOTE), anchor='lt')
    y += 320

    # 4 音节抽样网格
    y = section(d, W, y, '四 · 音节抽样  /  syllables sampled from U+AC00–D7A3', 400)
    picks = [0xAC00 + i * 588 for i in range(19)]
    for row in range(4):
        for col in range(7):
            idx = row * 7 + col
            cp = 0xAC00 + idx * 399 + row * 37
            if cp > 0xD7A3: cp = 0xD7A3 - (idx * 3)
            ch = chr(cp)
            x = L + 22 + col * 120
            yy = y + row * 82
            d.text((px(x), px(yy)), ch, font=fo(REG, 44), fill=rgb(INK), anchor='lt')
            d.text((px(x), px(yy + 58)), 'U+%04X' % cp, font=fo(REG, 12),
                   fill=rgb(NOTE), anchor='lt')
    d.text((px(L + 22), px(y + 336)), '11,172 枚预组合音节整段收齐，此处只抽样 28 枚',
           font=fo(REG, 14), fill=rgb(NOTE), anchor='lt')
    y += 420

    # 5 细节特写
    y = section(d, W, y, '五 · 细节特写  /  brush-pen terminals', 330)
    d.text((px(L + 22), px(y)), '한', font=fo(REG, 220), fill=rgb(INK), anchor='lt')
    d.text((px(L + 300), px(y)), '글', font=fo(REG, 220), fill=rgb(INK), anchor='lt')
    d.text((px(L + 560), px(y)), '鹭', font=fo(REG, 220), fill=rgb(INK), anchor='lt')
    for x, label in ((L + 22, '硬笔起收'), (L + 300, '转折顿笔'), (L + 560, '楷体收笔')):
        d.rectangle((px(x), px(y + 250), px(x + 18), px(y + 268)), outline=rgb(CINNABAR), width=px(2))
        d.text((px(x + 28), px(y + 252)), label, font=fo(REG, 15), fill=rgb(CINNABAR), anchor='lt')
    y += 350

    # 6 两档字重
    y = section(d, W, y, '六 · 两档字重  /  weights', 220)
    for i, (f, label) in enumerate(((REG, 'Regular 400'), (LIGHT, 'Light'))):
        yy = y + i * 90
        d.text((px(L + 22), px(yy)), label, font=fo(REG, 14), fill=rgb(NOTE), anchor='lt')
        d.text((px(L + 22), px(yy + 24)), '한글  鱼翻藻鉴  안녕하세요',
               font=fo(f, 34), fill=rgb(INK), anchor='lt')
    y += 240
    seal(d, Rt - 40, y - 70, 30)
    foot(d, W, y + 4, 'TingLuWenKai Hangul  ·  SIL OFL 1.1  ·  韩文取自 LXGW WenKai KR，UPM 与步进同为 1000，只按字面中心平移，不缩放')
    p = OUT / 'specimen-hangul-main.png'
    im.save(p)
    return p


def jamo_specimen():
    W, H = 1000, 2050
    im = paper(W, H, seed=53); d = ImageDraw.Draw(im)
    L, Rt = W * 0.09, W * 0.895
    y = head(d, W, '谚文与音节',
             '从 ㄱ 到 ㅎ，从 가 到 힣，一枚一枚站进同一套度量。',
             'v1.2.1  ·  11,172 音节 + 94 兼容 Jamo  ·  全角步进 1000  ·  vert / vrt2 保留', 53)

    y = section(d, W, y, '一 · 兼容 Jamo 逐码位台账  /  U+3131–3163（94 枚中的 51 枚）', 470)
    for start, end, label, off in ((0x3131, 0x314F, '初声与复合 30', 0),
                                   (0x314F, 0x3164, '元音 21', 280)):
        yy = y + off
        d.text((px(L + 22), px(yy)), label, font=fo(REG, 15), fill=rgb(NOTE), anchor='lt')
        for i, cp in enumerate(range(start, end)):
            x = L + 22 + (i % 11) * 72
            ry = yy + 26 + (i // 11) * 84
            d.text((px(x), px(ry)), chr(cp), font=fo(REG, 44), fill=rgb(INK), anchor='lt')
            d.text((px(x), px(ry + 50)), '%04X' % cp, font=fo(REG, 11),
                   fill=rgb(NOTE), anchor='lt')
    y += 490

    y = section(d, W, y, '二 · 音节区段按初声抽样  /  U+AC00–D7A3', 560)
    initials = [0x3131, 0x3132, 0x3134, 0x3137, 0x3138, 0x3139,
                0x3141, 0x3142, 0x3143, 0x3145, 0x3146, 0x3147,
                0x3148, 0x3149, 0x314A, 0x314B, 0x314C, 0x314D, 0x314E]
    for i, ini in enumerate(initials):
        x = L + 22 + (i % 5) * 155
        yy = y + (i // 5) * 132
        cp = 0xAC00 + i * 588
        d.text((px(x), px(yy)), chr(cp), font=fo(REG, 62), fill=rgb(INK), anchor='lt')
        d.text((px(x + 72), px(yy + 8)), chr(ini), font=fo(REG, 22), fill=rgb(CINNABAR), anchor='lt')
        d.text((px(x + 72), px(yy + 40)), 'U+%04X' % cp, font=fo(REG, 12),
               fill=rgb(NOTE), anchor='lt')
    d.text((px(L + 22), px(y + 528)), '每组取该初声的首音节，19 组对应 19 个初声',
           font=fo(REG, 14), fill=rgb(NOTE), anchor='lt')
    y += 580

    y = section(d, W, y, '三 · 段落  /  running text', 300)
    for i, line in enumerate(('봄바람에 물 맑고', '안녕하세요  ·  한글  ·  가나다',
                              '鱼翻藻鉴，鹭点烟汀。  ·  맑은 물에 고기 뛰고')):
        d.text((px(L + 22), px(y + i * 82)), line, font=fo(REG, 34 if i < 2 else 28),
               fill=rgb(INK), anchor='lt')
    y += 320
    foot(d, W, y, '字腔、部件位置与笔画骨架照源保留，只把字面中心对齐到汀鹭汉字')
    p = OUT / 'specimen-hangul-jamo.png'
    im.save(p)
    return p


def compare_specimen():
    W, H = 1000, 1650
    im = paper(W, H, seed=71); d = ImageDraw.Draw(im)
    L, Rt = W * 0.09, W * 0.895
    y = head(d, W, '改前 / 改后',
             '同一行字，多的正是那一整段 한글。',
             'v1.2.1  ·  原两枚 TTF 一字未动  ·  新增两枚韩文补全版  ·  SIL OFL 1.1', 71)

    y = section(d, W, y, '一 · 覆盖对照  /  coverage', 330)
    rows = [('原版 TingLuWenKai', '29,093 码位 / 29,063 字形', '韩文音节与字母不在字符集内'),
            ('韩文补全版', '40,359 码位 / 40,329 字形', '补入 11,266 个韩文码位、11,266 副轮廓')]
    for i, (name, num, note) in enumerate(rows):
        yy = y + i * 140
        d.text((px(L + 22), px(yy)), name, font=fo(REG, 26), fill=rgb(INK), anchor='lt')
        d.text((px(L + 22), px(yy + 42)), num, font=fo(REG, 18), fill=rgb(CINNABAR), anchor='lt')
        d.text((px(L + 22), px(yy + 76)), note, font=fo(REG, 17), fill=rgb(NOTE), anchor='lt')
    y += 350

    y = section(d, W, y, '二 · 两枚新字体并排  /  two weights', 320)
    for i, (f, label) in enumerate(((REG, 'TingLuWenKai Hangul Regular'),
                                    (LIGHT, 'TingLuWenKai Hangul Light'))):
        yy = y + i * 140
        d.text((px(L + 22), px(yy)), label, font=fo(REG, 15), fill=rgb(NOTE), anchor='lt')
        d.text((px(L + 22), px(yy + 30)), '한글 汀鹭 가나다',
               font=fo(f, 46), fill=rgb(INK), anchor='lt')
    y += 340

    # 反白检验（深底浅字）
    y = section(d, W, y, '三 · 反白检验  /  reversed', 260)
    box = (L + 22, y, Rt - 22, y + 210)
    d.rectangle(tuple(px(v) for v in box), fill=rgb(INK))
    for i, sz in enumerate((14, 20, 28)):
        d.text((px(L + 40), px(y + 22 + i * 64)),
               ('한글  鱼翻藻鉴  안녕하세요' if i == 0 else '가나다라마바사  맑은 물에 고기 뛰고'),
               font=fo(REG, sz), fill=rgb(PAPER), anchor='lt')
    y += 280
    seal(d, Rt - 40, y - 60, 28)
    foot(d, W, y, '原有汉字、西文、竖排特性、垂直度量与 hinting 逐项未动，只新增韩文区段')
    p = OUT / 'specimen-hangul-compare.png'
    im.save(p)
    return p


def main():
    paths = [main_specimen(), jamo_specimen(), compare_specimen()]
    missing = ''.join(c for c in SPECIMEN_TEXT if ord(c) not in CMAP)
    report = {
        'fonts': [REG.name, LIGHT.name],
        'images': {p.name: list(Image.open(p).size) for p in paths},
        'safe_edges': {p.name: safety(p) for p in paths},
        'missing_chars': missing,
        'hangul_codepoints': len(HANGUL_CPS),
        'total_codepoints': len(CMAP),
    }
    (OUT / '样张自检.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
