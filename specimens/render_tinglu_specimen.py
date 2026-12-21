# -*- coding: utf-8 -*-
"""汀鹭文楷 · 古风样张（书卷竖排风为主，纸样风颗粒为辅）

按 specimen_new.md：
  2 倍图（S=2），成品宽 1800 / 逻辑宽 900，四周 9% 安全边距；
  五区块顺序固定：头部 → 字符集总览 → 字号阶梯 → 段落样本(竖排栏) → 细节特写；
  固定浅底风格同图含反白块（10/12 两档）+ 页脚台账；
  竖排以右边界与列顶线为基准，标点走字体 vert 特性映射后的竖排字形；
  落款印章朱砂平涂方块，边长 ≤ 画布宽 8%。
"""
import json
import math
import random
from pathlib import Path

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

R = Path('/data/workspace')
SRC = R / '_tinglu'
REG = SRC / 'TingLuWenKai-Regular.ttf'
LIGHT = SRC / 'TingLuWenKai-Light.ttf'
OUT = R / '_tinglu_out'
OUT.mkdir(exist_ok=True)

S = 2                      # 2 倍图
W = 900                    # 逻辑宽
PAPER = '#F3EAD7'
INK = '#1E1A16'
NOTE = '#5E5446'
CINNABAR = '#B83222'
DARK = '#1E1A16'

def px(v): return int(round(v * S))
def font(path, size):     # size 为逻辑像素
    return ImageFont.truetype(str(path), px(size), layout_engine=ImageFont.Layout.RAQM)

def rgb(h):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

FREG = TTFont(str(REG))
CMAP = FREG.getBestCmap()
ORDER = FREG.getGlyphOrder()

# ---------------------------------------------------------------- vert 标点映射
GS = FREG['GSUB'].table
vert_pairs = {}
for i in {li for fr in GS.FeatureList.FeatureRecord if fr.FeatureTag in ('vert', 'vrt2')
          for li in fr.Feature.LookupListIndex}:
    for st in GS.LookupList.Lookup[i].SubTable:
        vert_pairs.update(getattr(st, 'mapping', {}))
rev = {g: cp for cp, g in CMAP.items()}
VERT_CHAR = {}
vert_pending = []
for src, dst in vert_pairs.items():
    if src in rev and dst in rev:
        VERT_CHAR[chr(rev[src])] = chr(rev[dst])
    else:
        vert_pending.append((src, dst))
print('vert 可用字符替换', len(VERT_CHAR), '| 无 cmap 的', len(vert_pending), flush=True)

def vertical(text):
    return ''.join(VERT_CHAR.get(c, c) for c in text)

# ---------------------------------------------------------------- 缺字过滤
WARN = []
def only(text):
    out = ''.join(c for c in text if ord(c) in CMAP)
    miss = ''.join(c for c in dict.fromkeys(text) if ord(c) not in CMAP)
    if miss: WARN.append(miss)
    return out

# ---------------------------------------------------------------- 颗粒底
def paper(w, h, seed=7):
    im = Image.new('RGB', (px(w), px(h)), rgb(PAPER))
    rnd = random.Random(seed)
    d = ImageDraw.Draw(im)
    # 极轻颗粒：缩略图里看不见
    for _ in range(int(w * h * 0.06)):
        x, y = rnd.randrange(px(w)), rnd.randrange(px(h))
        v = rnd.choice((-3, -2, 2, 3))
        c = tuple(max(0, min(255, q + v)) for q in rgb(PAPER))
        d.point((x, y), fill=c)
    return im

LADDER = [10, 12, 16, 24, 36, 48, 72]
HEADER_STEPS = [72, 54, 40.5, 30.4]     # 1.333 等比
MARGIN = W * 0.09                        # 9% = 81 逻辑
LEFT = MARGIN
RIGHT = W - MARGIN - 12

# ---------------------------------------------------------------- 主图
H = 2560                                  # 逻辑高
im = paper(W, H)
d = ImageDraw.Draw(im)
y = MARGIN

# 1 · 头部
f0 = font(REG, HEADER_STEPS[0])
d.text((px(LEFT), px(y)), '汀鹭文楷', font=f0, fill=INK, anchor='lt')
y += HEADER_STEPS[0] * 1.18
d.text((px(LEFT), px(y)), 'TingLuWenKai', font=font(REG, HEADER_STEPS[1]), fill=INK, anchor='lt')
y += HEADER_STEPS[1] * 1.22
d.text((px(LEFT), px(y)), 'Light / Regular  ·  v1.000  ·  SIL OFL 1.1  ·  2026.12.21',
       font=font(REG, HEADER_STEPS[3]), fill=NOTE, anchor='lt')
y += HEADER_STEPS[3] * 1.6 + 46

# 2 · 字符集总览
d.text((px(LEFT), px(y)), '字符集总览 / CHARACTER SET', font=font(REG, 10), fill=NOTE, anchor='lt')
y += 22
latin = only('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz')
digits = only('0123456789')
punct = only('.,:;!?()[]{}<>/\\-—·「」《》、。，')
cjk = only('汀鹭文楷魚翻藻鑑煙雨一蓑任平生但遠山長雲山亂曉山青')
kana = only('あいうえおかきくけこアイウエオカキクケコ')
GSIZE, GCELL = 20, 20
row = 0
for label, s in [('LATIN', latin), ('DIGITS & PUNCT', digits + punct), ('CJK', cjk), ('KANA', kana)]:
    items = list(s)
    per = 30
    for i in range(0, len(items), per):
        chunk = items[i:i + per]
        d.text((px(LEFT), px(y)), label if i == 0 else '', font=font(REG, 10), fill=NOTE, anchor='lt')
        for j, c in enumerate(chunk):
            d.text((px(LEFT + 110 + j * GCELL), px(y)), c, font=font(REG, GSIZE), fill=INK, anchor='lt')
        y += GSIZE * 1.45
    row += 1
    y += 6
y += 30

# 3 · 字号阶梯（阶梯递进）
d.text((px(LEFT), px(y)), '字号阶梯 / SIZE LADDER', font=font(REG, 10), fill=NOTE, anchor='lt')
y += 22
ladder_sample = only('鱼翻藻鉴，鹭点烟汀。但远山长，云山乱，晓山青。')
for s in LADDER:
    txt = ladder_sample[:max(6, min(len(ladder_sample), int(500 / s)))]
    d.text((px(LEFT), px(y)), txt, font=font(REG, s), fill=INK, anchor='lt')
    d.text((px(RIGHT - 70), px(y + s * 0.42)), f'{s}', font=font(REG, 10), fill=NOTE, anchor='lt')
    y += s * 1.45
y += 32

# 反白块（固定浅底风格必配，10 / 12 两档）
BLOCK_H = 104
d.rectangle((px(LEFT), px(y), px(RIGHT), px(y + BLOCK_H)), fill=rgb(DARK))
by = y + 20
for s in (10, 12):
    t = only('汀鹭文楷 鱼翻藻鉴 鹭点烟汀 2026 / TingLuWenKai')
    d.text((px(LEFT + 16), px(by)), t, font=font(REG, s), fill=PAPER, anchor='lt')
    d.text((px(RIGHT - 78), px(by)), f'{s} 反白', font=font(REG, 10), fill='#C9BDA6', anchor='lt')
    by += s * 1.45 + 12
d.text((px(LEFT), px(y + BLOCK_H + 10)), '反白块 · 浅底风格反向检验，取阶梯最小的两档',
       font=font(REG, 10), fill=NOTE, anchor='lt')
y += BLOCK_H + 48

# 4 · 段落样本 = 竖排栏（书卷竖排风默认搭配）
POEM = ('一叶舟轻，双桨鸿惊。水天清、影湛波平。鱼翻藻鉴，鹭点烟汀。'
        '过沙溪急，霜溪冷，月溪明。重重似画，曲曲如屏。算当年、虚老严陵。'
        '君臣一梦，今古空名。但远山长，云山乱，晓山青。')
POEM = vertical(only(POEM))
VSIZE = 36
CELL_H = VSIZE * 1.45          # 52.2 逻辑
COL_W = VSIZE * 1.8            # 64.8 逻辑，列间距 0.8 字身
PER_COL = 16
cols = [POEM[i:i + PER_COL] for i in range(0, len(POEM), PER_COL)]
# 最右一列竖写字体名（书卷竖排风规定），最左一列题记
cols = [list(only('汀鹭文楷'))] + [list(c) for c in cols] + [list(only('宋 蘇軾 行香子 過七里瀨'))]
COL_TOP = y + 32
d.text((px(LEFT), px(y)), '竖排栏 / VERTICAL SETTING  ·  苏轼《行香子·过七里濑》',
       font=font(REG, 10), fill=NOTE, anchor='lt')
for ci, col in enumerate(cols[:-1]):
    cx = RIGHT - VSIZE - ci * COL_W      # 右边界起，从右向左
    fcol = font(REG, VSIZE)
    for ri, ch in enumerate(col):
        d.text((px(cx), px(COL_TOP + ri * CELL_H)), ch, font=fcol, fill=INK, anchor='lt')
# 最左题记列用标注色、字号降两级
cx = RIGHT - VSIZE - (len(cols) - 1) * COL_W
for ri, ch in enumerate(cols[-1]):
    d.text((px(cx), px(COL_TOP + ri * CELL_H)), ch, font=font(REG, 16), fill=NOTE, anchor='lt')
y = COL_TOP + PER_COL * CELL_H + 56

# 5 · 细节特写
d.text((px(LEFT), px(y)), '细节特写 / DETAIL', font=font(REG, 10), fill=NOTE, anchor='lt')
y += 22
BIG = 220
word = only('汀鹭')
fbig = font(REG, BIG)
for i, ch in enumerate(word):
    d.text((px(LEFT + i * BIG * 1.05), px(y)), ch, font=fbig, fill=INK, anchor='lt')
# 三个朱砂小方标：按真实墨迹像素找字腔、收笔角度、笔画端点
tmp = Image.new('L', (px(BIG * 1.1), px(BIG * 1.3)), 0)
ImageDraw.Draw(tmp).text((0, 0), word[0], font=fbig, fill=255, anchor='lt')
bb = tmp.getbbox()
marks = [
    (LEFT + (bb[0] / S + bb[2] / S) / 2, y + bb[1] / S + 12, '字腔'),
    (LEFT + bb[2] / S - 8, y + (bb[1] + bb[3]) / S * 0.72, '收笔角度'),
    (LEFT + bb[0] / S + 10, y + bb[3] / S - 14, '笔画端点'),
]
for mx, my, label in marks:
    d.rectangle((px(mx - 2), px(my - 2), px(mx + 2), px(my + 2)), fill=rgb(CINNABAR))
for k, (_, _, label) in enumerate(marks):
    d.text((px(LEFT + BIG * 2.2), px(y + 20 + k * 30)), label, font=font(REG, 10), fill=NOTE, anchor='lt')
d.text((px(LEFT), px(y + BIG * 1.18)), '真实轮廓，非替代稿  ·  放大 220 逻辑像素（成品 440 像素）',
       font=font(REG, 10), fill=NOTE, anchor='lt')
y += BIG * 1.18 + 44

# 落款印章（朱砂平涂方块，边长 ≤ 画布宽 8%）
SEAL = 60
sx, sy = RIGHT - SEAL, y - BIG * 1.18 - 44
d.rectangle((px(sx), px(sy), px(sx + SEAL), px(sy + SEAL)), fill=rgb(CINNABAR))
for i, ch in enumerate('汀鹭'):
    d.text((px(sx + SEAL * 0.28), px(sy + 7 + i * 24)), ch, font=font(REG, 20), fill=PAPER, anchor='lt')

# 页脚台账
d.text((px(LEFT), px(H - MARGIN - 12)),
       'v1.000  ·  29,063 字形 / 29,093 码位  ·  SIL OFL 1.1  ·  UPM 1000  ·  build TingLu-20261221',
       font=font(REG, 10), fill=NOTE, anchor='lt')
im.save(OUT / '汀鹭文楷-书卷竖排风样张.png', 'PNG', optimize=True)
print('主图', im.size, '| 竖排列数', len(cols), '| 词字数', len(POEM), flush=True)

# ---------------------------------------------------------------- 竖版 4:5 精简
VW, VH = 1000, 1250
v = paper(VW, VH, seed=11)
dv = ImageDraw.Draw(v)
VL, VR = VW * 0.09, VW * 0.91 - 10
vy = VW * 0.09
dv.text((px(VL), px(vy)), '汀鹭文楷', font=font(REG, 72), fill=INK, anchor='lt')
vy += 72 * 1.2
dv.text((px(VL), px(vy)), 'TingLuWenKai  ·  Regular  ·  v1.000  ·  SIL OFL 1.1  ·  2026.12.21',
        font=font(REG, 18), fill=NOTE, anchor='lt')
vy += 60
# 字符集总览（精简，每行不超过 30 字，em 格宽 26）
dv.text((px(VL), px(vy)), '字符集总览 / CHARACTER SET', font=font(REG, 10), fill=NOTE, anchor='lt')
vy += 24
for line in [only('ABCDEFGHIJKLMNOPQRSTUVWXYZ'),
             only('0123456789 汀鹭文楷鱼翻藻鉴鹭点烟汀'),
             only('あいうえお アイウエオ 、。，「」《》')]:
    for j, c in enumerate(line[:30]):
        dv.text((px(VL + j * 26), px(vy)), c, font=font(REG, 20), fill=INK, anchor='lt')
    vy += 36
vy += 30
# 竖排词句（精简画布里替换段落样本）
VS2, CH2, CW2, PER2 = 40, 40 * 1.45, 40 * 1.8, 10
VERSE = vertical(only('鱼翻藻鉴，鹭点烟汀。但远山长，云山乱，晓山青。'))
cc = [list(only('汀鹭文楷'))] + [list(VERSE[i:i + PER2]) for i in range(0, len(VERSE), PER2)]
TOP2 = vy
for ci, col in enumerate(cc):
    cx = VR - VS2 - ci * CW2
    for ri, ch in enumerate(col):
        dv.text((px(cx), px(TOP2 + ri * CH2)), ch, font=font(REG, VS2), fill=INK, anchor='lt')
vy = TOP2 + PER2 * CH2 + 40
# 字重阶梯：两档同源字重，字号 24，右侧标注轨
dv.text((px(VL), px(vy)), '字重阶梯 / WEIGHTS', font=font(REG, 10), fill=NOTE, anchor='lt')
vy += 20
for label, path in [('Light', LIGHT), ('Regular', REG)]:
    dv.text((px(VL), px(vy)), only('一蓑烟雨任平生'), font=font(path, 24), fill=INK, anchor='lt')
    dv.text((px(VR - 170), px(vy + 6)), label + '  ·  OS/2 400', font=font(REG, 10), fill=NOTE, anchor='lt')
    vy += 24 * 1.45
# 落款印章放右侧留白，不占垂直空间
SE2 = 56
sy2 = TOP2 + PER2 * CH2 + 40
dv.rectangle((px(VR - SE2), px(sy2), px(VR), px(sy2 + SE2)), fill=rgb(CINNABAR))
for i, ch in enumerate('汀鹭'):
    dv.text((px(VR - SE2 + SE2 * 0.28), px(sy2 + 6 + i * 22)), ch, font=font(REG, 19), fill=PAPER, anchor='lt')
dv.text((px(VL), px(VH - VW * 0.09 - 12)),
        'v1.000  ·  29,093 码位  ·  SIL OFL 1.1  ·  穗穗念  ·  build TingLu-20261221',
        font=font(REG, 10), fill=NOTE, anchor='lt')
v.save(OUT / '汀鹭文楷-竖版预览.png', 'PNG', optimize=True)
print('竖版', v.size, flush=True)

# ---------------------------------------------------------------- 反向检验图
RW, RH = 800, 400
r = Image.new('RGB', (px(RW), px(RH)), rgb(DARK))
dr = ImageDraw.Draw(r)
RL = RW * 0.09
ry = 120
dr.text((px(RL), px(ry - 40)), '反向检验 / REVERSE CHECK  ·  深底浅字，10 与 12 两档',
        font=font(REG, 10), fill='#C9BDA6', anchor='lt')
for s in (10, 12):
    dr.text((px(RL), px(ry)), only('汀鹭文楷 鱼翻藻鉴 鹭点烟汀 一蓑烟雨任平生 TingLuWenKai 2026'),
            font=font(REG, s), fill=PAPER, anchor='lt')
    dr.text((px(RW * 0.91 - 70), px(ry)), f'{s}', font=font(REG, 10), fill='#C9BDA6', anchor='lt')
    ry += s * 1.45 + 34
dr.text((px(RL), px(ry + 20)), only('但远山长，云山乱，晓山青。'), font=font(REG, 24), fill=PAPER, anchor='lt')
r.save(OUT / '汀鹭文楷-反向检验.png', 'PNG', optimize=True)
print('反向检验', r.size, flush=True)

# ---------------------------------------------------------------- 自检
def safety(path):
    a = Image.open(path).convert('RGB')
    import numpy as np
    arr = np.array(a).astype(int)
    bg = np.array(rgb(PAPER if '反向' not in path.name else DARK))
    diff = (np.abs(arr - bg).sum(axis=2) > 24)
    h, w = diff.shape
    m = int(min(h, w) * 0.09)
    return [int(x.sum()) for x in (diff[:m, :], diff[-m:, :], diff[:, :m], diff[:, -m:])]

report = {
    'style': '书卷竖排风（主）+ 纸样风颗粒（辅）',
    'fonts': ['TingLuWenKai-Regular.ttf', 'TingLuWenKai-Light.ttf'],
    'scale': S, 'logical_width': W, 'safety_margin': MARGIN,
    'vertical_columns': len(cols), 'vertical_chars_per_column': PER_COL,
    'vert_char_replacements': len(VERT_CHAR),
    'blocks': ['头部', '字符集总览', '字号阶梯(阶梯递进)', '竖排栏', '细节特写'],
    'addons': ['反白块(10/12)', '页脚台账'],
    'missing_chars_warnings': sorted(set(''.join(WARN))),
    'safe_edges': {p.name: safety(p) for p in sorted(OUT.glob('*.png'))},
}
(OUT / '样张自检.json').write_text(json.dumps(report, ensure_ascii=False, indent=2))
print(json.dumps(report, ensure_ascii=False, indent=2), flush=True)
