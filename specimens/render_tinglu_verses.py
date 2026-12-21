# -*- coding: utf-8 -*-
"""汀鹭文楷 · 题词头图与诗句集预览

头图按 specimen_new.md 版式 16（2:1 精简画布，2000×1000 成品 / 逻辑 1000×500）：
左侧四成放头部元数据，右侧六成竖排主推题词，缩到 640 宽仍清楚。
诗句集按书卷竖排风，五条诗从右向左各一列，标点走字体 vert 映射。
"""
import json
import random
from pathlib import Path

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

R = Path('/data/workspace')
REG = R / '_tinglu/TingLuWenKai-Regular.ttf'
OUT = R / '_tinglu_verses'
OUT.mkdir(exist_ok=True)
S = 2
PAPER = '#F3EAD7'; INK = '#1E1A16'; NOTE = '#5E5446'; CINNABAR = '#B83222'

def px(v): return int(round(v * S))
def font(sz): return ImageFont.truetype(str(REG), px(sz), layout_engine=ImageFont.Layout.RAQM)
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def paper(w, h, seed=7):
    im = Image.new('RGB', (px(w), px(h)), rgb(PAPER))
    rnd = random.Random(seed); d = ImageDraw.Draw(im)
    for _ in range(int(w * h * 0.06)):
        x, y = rnd.randrange(px(w)), rnd.randrange(px(h))
        v = rnd.choice((-3, -2, 2, 3))
        d.point((x, y), fill=tuple(max(0, min(255, q + v)) for q in rgb(PAPER)))
    return im

F = TTFont(str(REG)); CMAP = F.getBestCmap()
GS = F['GSUB'].table
vert_pairs = {}
for i in {li for fr in GS.FeatureList.FeatureRecord if fr.FeatureTag in ('vert', 'vrt2')
          for li in fr.Feature.LookupListIndex}:
    for st in GS.LookupList.Lookup[i].SubTable:
        vert_pairs.update(getattr(st, 'mapping', {}))
rev = {g: cp for cp, g in CMAP.items()}
VERT_CHAR = {chr(rev[a]): chr(rev[b]) for a, b in vert_pairs.items() if a in rev and b in rev}
def vertical(t): return ''.join(VERT_CHAR.get(c, c) for c in t)

VERSES = [
    ('鱼翻藻鉴，鹭点烟汀。', '苏轼《行香子·过七里濑》', '水清如镜，游鱼跃出；沙洲之上，白鹭点点。'),
    ('黄鹤矶头，白鹭汀洲，烟水共悠悠。', '张可久《寨儿令》', '更悠远，有江天辽阔感。'),
    ('数树梨花，晚风吹堕半汀鹭。', '吴文英《齐天乐》', '梨花如白鹭落满沙汀，比喻极巧。'),
    ('下长汀，临深渡，惊起一行沙鹭。', '李珣《渔歌子》', '有动势，一行白鹭惊起。'),
    ('靃靡汀草碧，淋森鹭毛白。', '顾况《白鹭汀》', '青草配白羽，色彩感最强。'),
]

def safety(path):
    import numpy as np
    a = np.array(Image.open(path).convert('RGB')).astype(int)
    diff = (np.abs(a - np.array(rgb(PAPER))).sum(axis=2) > 24)
    h, w = diff.shape; m = int(min(h, w) * 0.09)
    return [int(x.sum()) for x in (diff[:m, :], diff[-m:, :], diff[:, :m], diff[:, -m:])]

# ---------------------------------------------------------------- 1 · 2:1 头图
W, H = 1000, 500
im = paper(W, H, seed=23); d = ImageDraw.Draw(im)
L, RT = W * 0.09, W * 0.91
# 左侧四成：头部（72 / 57.6 / 46.1，1.25 等比）
d.text((px(L), px(80)), '汀鹭文楷', font=font(72), fill=INK, anchor='lt')
d.text((px(L), px(80 + 72 * 1.18)), '鱼翻藻鉴，鹭点烟汀。', font=font(28), fill=INK, anchor='lt')
d.text((px(L), px(80 + 72 * 1.18 + 46)), '取意汀洲白鹭，笔画舒展，气质温润。', font=font(16), fill=NOTE, anchor='lt')
d.text((px(L), px(H - 100)), 'TingLuWenKai  ·  v1.000  ·  SIL OFL 1.1  ·  2026.12.21',
       font=font(13), fill=NOTE, anchor='lt')
d.text((px(L), px(H - 76)), '穗穗念  ·  29,093 码位  ·  苏轼《行香子·过七里濑》',
       font=font(13), fill=NOTE, anchor='lt')
# 右侧六成：主推题词竖排两列，从右向左；标点走 vert
VS, CH, CW = 58, 58 * 1.45, 58 * 1.8
VERSE = vertical(VERSES[0][0])
cols = [list(VERSE[:5]), list(VERSE[5:])]
TOP = 66
for ci, col in enumerate(cols):
    cx = RT - VS - ci * CW
    for ri, ch in enumerate(col):
        d.text((px(cx), px(TOP + ri * CH)), ch, font=font(VS), fill=INK, anchor='lt')
# 朱砂印
SEAL = 56
sx, sy = W * 0.56, H - 180
d.rectangle((px(sx), px(sy), px(sx + SEAL), px(sy + SEAL)), fill=rgb(CINNABAR))
for i, ch in enumerate('汀鹭'):
    d.text((px(sx + SEAL * 0.28), px(sy + 6 + i * 22)), ch, font=font(19), fill=PAPER, anchor='lt')
im.save(OUT / '汀鹭文楷-题词头图.png', 'PNG', optimize=True)
print('头图', im.size, flush=True)

# ---------------------------------------------------------------- 2 · 诗句集（4:5 竖版）
VW, VH = 1000, 1250
v = paper(VW, VH, seed=31); dv = ImageDraw.Draw(v)
VL, VR = VW * 0.09, VW * 0.91 - 10
vy = VW * 0.09
dv.text((px(VL), px(vy)), '汀鹭诗句集', font=font(60), fill=INK, anchor='lt')
vy += 60 * 1.18
dv.text((px(VL), px(vy)), 'TingLuWenKai  ·  v1.000  ·  SIL OFL 1.1  ·  2026.12.21  ·  穗穗念',
        font=font(15), fill=NOTE, anchor='lt')
vy += 56
# 五条诗竖排，从右向左；标点走 vert
VS2, CH2, CW2 = 32, 32 * 1.45, 32 * 1.8
TOP2 = vy
for ci, (text, src, note) in enumerate(VERSES):
    col = list(vertical(text))
    cx = VR - VS2 - ci * CW2
    for ri, ch in enumerate(col):
        dv.text((px(cx), px(TOP2 + ri * CH2)), ch, font=font(VS2), fill=INK, anchor='lt')
vy = TOP2 + max(len(list(vertical(t))) for t, _, _ in VERSES) * CH2 + 34
# 出处与释义横排（标注字号 10，左对齐共用左边界）
for i, (text, src, note) in enumerate(VERSES):
    dv.text((px(VL), px(vy)), f'{i + 1}  {src}  ·  {note}', font=font(12), fill=NOTE, anchor='lt')
    vy += 22
vy += 14
dv.text((px(VL), px(vy)), '五条皆以汀鹭文楷排就，标点取字体自带 vert 竖排形式；无替代稿，无第二副字体。',
        font=font(12), fill=NOTE, anchor='lt')
# 朱砂印移到头部右侧留白，不占垂直空间
SE2 = 56
sy2 = VW * 0.09
dv.rectangle((px(VR - SE2), px(sy2), px(VR), px(sy2 + SE2)), fill=rgb(CINNABAR))
for i, ch in enumerate('汀鹭'):
    dv.text((px(VR - SE2 + SE2 * 0.28), px(sy2 + 6 + i * 22)), ch, font=font(19), fill=PAPER, anchor='lt')
dv.text((px(VL), px(VH - VW * 0.09 - 24)),
        'v1.000  ·  29,093 码位  ·  SIL OFL 1.1  ·  build TingLu-verses-20261221',
        font=font(10), fill=NOTE, anchor='lt')
v.save(OUT / '汀鹭文楷-诗句集.png', 'PNG', optimize=True)
print('诗句集', v.size, flush=True)

rep = {
    'headline': '鱼翻藻鉴，鹭点烟汀。 —— 苏轼《行香子·过七里濑》',
    'verses': [{'text': t, 'source': s, 'note': n} for t, s, n in VERSES],
    'vert_replacements': len(VERT_CHAR),
    'missing_chars': ''.join(c for t, s, n in VERSES for c in dict.fromkeys(t + s + n) if ord(c) not in CMAP),
    'safe_edges': {p.name: safety(p) for p in sorted(OUT.glob('*.png'))},
}
(OUT / '诗句图自检.json').write_text(json.dumps(rep, ensure_ascii=False, indent=2))
print(json.dumps(rep, ensure_ascii=False, indent=2), flush=True)
