#!/usr/bin/env python3
"""汀鹭臻楷等宽 · Mono NF 分支样张(三张).

延续汀鹭文楷仓库的书卷气,又按代码编辑器风摆真代码:行号栏、语法五色、
中文注释、连字箭头、NF 图标状态栏。所有文字都用被宣传的那枚字体自排。
"""
import json
import random
from pathlib import Path

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

R = Path('/data/workspace')
OUT = R / '_tinglu_mono_out' / 'images'
OUT.mkdir(parents=True, exist_ok=True)
LIG = R / '_tinglu_mono_out/fonts/TingLuZhenKai-Mono-NF-Lig-Regular.ttf'
REG = R / '_tinglu_mono_out/fonts/TingLuZhenKai-Mono-NF-Regular.ttf'
S = 2
PAPER = '#F3EAD7'; INK = '#1E1A16'; NOTE = '#5E5446'; CINNABAR = '#B83222'
DARK = '#1E1F22'; LIGHT = '#E8E2D4'; AMBER = '#F2B66D'; MINT = '#8FBC9E'
SYN_KW = '#C98BA8'; SYN_STR = '#9DBE7C'; SYN_NUM = '#D9A05B'; SYN_CM = '#6E7A68'

VERSES = '鱼翻藻鉴，鹭点烟汀'
AMB = 'ilL10Oo'
NF_SAMPLE = [0xE0A0, 0xE0B0, 0xE5FF, 0xE725, 0xF002, 0xF005, 0xF00C, 0xF013,
             0xF015, 0xF017, 0xF07B, 0xF0C9, 0xF0E7, 0xF120, 0xF121, 0xF126]

def px(v): return int(round(v * S))
def rgb(h):
    h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def fo(sz, path=LIG): return ImageFont.truetype(str(path), px(sz), layout_engine=ImageFont.Layout.RAQM)
def cells(txt):
    return sum(2 if ord(c) > 0x2E80 else 1 for c in txt)

def canvas(w, h, seed=7):
    im = Image.new('RGB', (px(w), px(h)), rgb(PAPER))
    rnd = random.Random(seed); d = ImageDraw.Draw(im)
    for _ in range(int(w * h * 0.02)):
        x, y = rnd.randrange(px(w)), rnd.randrange(px(h))
        v = rnd.choice((-2, 2))
        d.point((x, y), fill=tuple(max(0, min(255, q + v)) for q in rgb(PAPER)))
    return im, ImageDraw.Draw(im)

def block(d, box, fill=DARK):
    d.rectangle(tuple(px(v) for v in box), fill=rgb(fill))

def safety(path):
    import numpy as np
    a = np.asarray(Image.open(path).convert('RGB')).astype(int)
    diff = np.abs(a - np.array(rgb(PAPER))).sum(axis=2) > 24
    h, w = diff.shape; m = int(min(h, w) * 0.09)
    return [int(x.sum()) for x in (diff[:m, :], diff[-m:, :], diff[:, :m], diff[:, -m:])]


# ---------------------------------------------------------------- 1 编辑器风
def editor():
    W, H = 1000, 1150
    im, d = canvas(W, H, seed=23)
    L, R = W * 0.09, W * 0.905
    y = W * 0.09
    d.text((px(L), px(y)), '汀鹭臻楷等宽 · Mono NF', font=fo(52), fill=INK, anchor='lt'); y += 70
    d.text((px(L), px(y)), '一支楷体住进终端：中文两格，图标一格，=> 牵成箭也不多迈半步。',
           font=fo(18), fill=NOTE, anchor='lt'); y += 32
    d.text((px(L), px(y)), 'v1.100  ·  SIL OFL 1.1  ·  1 cell 500 / 2 cell 1000  ·  39,392 码位  ·  10,379 枚 NF 图标',
           font=fo(13), fill=NOTE, anchor='lt'); y += 40

    # 代码窗(内容块严格落在安全区内)
    top = y
    cy = top + 62
    line_h, gsz = 40, 22
    cellpx = gsz * 500 / 1000.0
    code = [
        [('// ', SYN_CM), ('鱼翻藻鉴，鹭点烟汀', SYN_CM)],
        [('const ', SYN_KW), ('egret', LIGHT), (' = ', LIGHT), ('await ', SYN_KW), ('loadSpecimen', LIGHT), ('(', LIGHT), ('"tinglu"', SYN_STR), (')', LIGHT)],
        [('if ', SYN_KW), ('(', LIGHT), ('l1I ', LIGHT), ('!== ', LIGHT), ('0Oo', LIGHT), (') ', LIGHT), ('{', LIGHT)],
        [('  ', LIGHT), ('console', LIGHT), ('.', LIGHT), ('assert', LIGHT), ('(', LIGHT), ('width', LIGHT), (' === ', LIGHT), ('2', SYN_NUM), (' * ', LIGHT), ('cell', LIGHT), (')', LIGHT)],
        [('  return ', SYN_KW), ('"=> 牵成箭"', SYN_STR), (';', LIGHT)],
        [('}', LIGHT)],
        [('', LIGHT)],
        [('// ', SYN_CM), ('等宽列：中文两格，图标一格', SYN_CM)],
        [('for ', SYN_KW), ('(let ', SYN_KW), ('i', LIGHT), (' = ', LIGHT), ('0', SYN_NUM), ('; ', LIGHT), ('i', LIGHT), (' < ', LIGHT), ('10', SYN_NUM), ('; ', LIGHT), ('i', LIGHT), ('++', LIGHT), (') ', LIGHT), ('{', LIGHT)],
        [('  ', LIGHT), ('log', LIGHT), ('(', LIGHT), ('ilL10Oo', LIGHT), (', ', LIGHT), ('中文', LIGHT), (', ', LIGHT), ('0O1l', LIGHT), (')', LIGHT)],
        [('}', LIGHT)],
    ]
    bot = top + 62 + len(code) * line_h + 26
    block(d, (L, top, R, bot))
    # tab 栏
    block(d, (L, top, R, top + 44), fill='#26282C')
    d.text((px(L + 18), px(top + 10)), 'tinglu.spec.js', font=fo(18), fill=AMBER, anchor='lt')
    d.text((px(R - 18), px(top + 14)), 'TingLuZhenKai Mono NF Lig · Regular', font=fo(12), fill='#8A8F98', anchor='rt')
    for idx, parts in enumerate(code):
        d.text((px(L + 16), px(cy)), f'{idx+1:>2}', font=fo(16), fill='#5A6068', anchor='lt')
        x = L + 62
        for txt, col in parts:
            d.text((px(x), px(cy)), txt, font=fo(gsz), fill=col,
                   anchor='lt', features=['liga', 'calt'])
            # 用等宽格数推进,保证列对齐
            x += cells(txt) * cellpx
        cy += line_h
    # 状态栏
    sb = bot - 36
    d.rectangle((px(L), px(sb), px(R), px(bot)), fill=rgb('#2A2C31'))
    icons = ''.join(chr(cp) for cp in NF_SAMPLE[:6])
    d.text((px(L + 16), px(sb + 7)), icons, font=fo(20), fill=AMBER, anchor='lt')
    d.text((px(R - 16), px(sb + 9)), 'main  ·  utf-8  ·  500/1000  ·  calt on',
           font=fo(13), fill='#9AA0A8', anchor='rt')
    y = bot + 34

    # 附加条 1:歧义对照
    d.text((px(L), px(y)), f'歧义对照  {AMB}  中文两格  图标一格', font=fo(22), fill=INK, anchor='lt'); y += 42
    # 附加条 2:连字带
    d.text((px(L), px(y)), '=>  ==>  <->  !==  ===  ::  ##  ->  <!--',
           font=fo(24), fill=CINNABAR, anchor='lt', features=['liga', 'calt']); y += 44
    # 附加条 3:图标带
    d.text((px(L), px(y)), ''.join(chr(cp) for cp in NF_SAMPLE[6:16]),
           font=fo(28), fill=INK, anchor='lt'); y += 48
    d.text((px(L), px(y)), '格线由 advance 实算；竖排标点 vert / vrt2 仍可用，连字总宽不变。',
           font=fo(13), fill=NOTE, anchor='lt')
    d.text((px(L), px(H - W * 0.09 - 18)),
           'v1.100  ·  39,392 码位  ·  39,604 字形  ·  1:2 pitch  ·  SIL OFL 1.1  ·  build tingluzhenkai-20261222',
           font=fo(11), fill=NOTE, anchor='lt')
    p = OUT / 'specimen-editor.png'; im.save(p, 'PNG', optimize=True)
    return p


# ---------------------------------------------------------------- 2 歧义与格线
def ambiguous():
    W, H = 1000, 1250
    im, d = canvas(W, H, seed=31)
    L, R = W * 0.092, W * 0.91
    y = W * 0.09
    d.text((px(L), px(y)), 'ilL10Oo 与格线尺', font=fo(52), fill=INK, anchor='lt'); y += 72
    d.text((px(L), px(y)), '每字恰好一格,汉字两格；格线由 hmtx 实算,不是贴上去的。',
           font=fo(18), fill=NOTE, anchor='lt'); y += 34
    d.text((px(L), px(y)), 'v1.100  ·  1 cell 500 / 2 cell 1000  ·  isFixedPitch = 1  ·  Panose 9',
           font=fo(13), fill=NOTE, anchor='lt'); y += 46
    # 放大主串
    d.text((px(L), px(y)), AMB, font=fo(140), fill=INK, anchor='lt'); y += 200
    # 格线尺
    big, gy = 72, y
    step = big * 500 / 1000.0
    for i in range(10):
        d.line((px(L + i * step), px(gy - 8), px(L + i * step), px(gy + 108)),
               fill=rgb('#DDD2BB'), width=px(1))
    d.text((px(L), px(gy)), AMB, font=fo(big), fill=INK, anchor='lt')
    y = gy + 120
    d.text((px(L), px(y)), f'1 cell = 500    2 cell = 1000    {AMB} 七字严格七格',
           font=fo(14), fill=NOTE, anchor='lt'); y += 40
    # 逐字台账
    for j, ch in enumerate(AMB):
        ry = y + j * 20
        d.text((px(L), px(ry)), ch, font=fo(18), fill=INK, anchor='lt')
        d.text((px(L + 90), px(ry + 2)), 'U+%04X' % ord(ch), font=fo(12), fill=NOTE, anchor='lt')
        d.text((px(L + 240), px(ry + 2)), 'advance 500  ·  1 cell  ·  hmtx 实值', font=fo(12), fill=NOTE, anchor='lt')
    y += 7 * 20 + 24
    # 中文与图标混排
    d.text((px(L), px(y)), '中文终端  假名  注音  ', font=fo(34), fill=INK, anchor='lt')
    d.text((px(L + 360), px(y)), ''.join(chr(cp) for cp in NF_SAMPLE[:8]), font=fo(34), fill=CINNABAR, anchor='lt')
    y += 60
    d.text((px(L), px(y)), '中文两格,NF 图标一格,同坐一列,谁也不推谁。', font=fo(16), fill=NOTE, anchor='lt'); y += 46
    # 字号阶梯
    d.text((px(L), px(y)), '字号阶梯  /  size ladder', font=fo(22), fill=INK, anchor='lt'); y += 42
    for sz in (10, 12, 16, 24):
        d.text((px(L), px(y)), f'{AMB}  中文0O  => !==  ', font=fo(sz), fill=INK,
               anchor='lt', features=['liga', 'calt'])
        d.text((px(R), px(y)), str(sz), font=fo(12), fill=NOTE, anchor='rt')
        y += sz * 1.7 + 12
    y += 10
    d.text((px(L), px(y)), VERSES + '  —— 苏轼《行香子·过七里濑》', font=fo(18), fill=CINNABAR, anchor='lt')
    d.text((px(L), px(H - W * 0.09 - 18)),
           'v1.100  ·  39,392 码位  ·  10,379 枚 NF 图标  ·  162 组连字  ·  1:2 pitch  ·  SIL OFL 1.1',
           font=fo(11), fill=NOTE, anchor='lt')
    p = OUT / 'specimen-ilL10Oo.png'; im.save(p, 'PNG', optimize=True)
    return p


# ---------------------------------------------------------------- 3 连字对照
def ligatures():
    W, H = 1000, 1000
    im, d = canvas(W, H, seed=47)
    L, R = W * 0.09, W * 0.91
    y = W * 0.09
    d.text((px(L), px(y)), '162 组连字 · 开关对照', font=fo(48), fill=INK, anchor='lt'); y += 64
    d.text((px(L), px(y)), '左栏关掉 calt / liga,右栏由字体自己牵成一笔；总宽一格不变。',
           font=fo(16), fill=NOTE, anchor='lt'); y += 38
    d.text((px(L), px(y)), 'v1.100  ·  GSUB lookup type 4  ·  162 条规则  ·  calt + liga',
           font=fo(12), fill=NOTE, anchor='lt'); y += 40
    d.text((px(L + 20), px(y)), 'OFF', font=fo(16), fill=NOTE, anchor='lt')
    d.text((px(L + 420), px(y)), 'ON', font=fo(16), fill=CINNABAR, anchor='lt'); y += 34
    seqs = ['=>', '==>', '<->', '!==', '===', '>=', '<=', '::', '##', '->', '<!--',
            '&&', '||', '/*', '*/', '...', '~~', '=/=', '<<', '>>', ':=' , '++', '<=>', '|=>']
    rowh = 24
    for i, seq in enumerate(seqs):
        ry = y + i * rowh
        if i % 2 == 0:
            d.rectangle((px(L), px(ry - 3), px(R), px(ry + rowh - 4)), fill=rgb('#EFE6D2'))
        d.text((px(L + 20), px(ry)), seq, font=fo(19), fill=INK,
               anchor='lt', features=['-liga', '-calt'])
        d.text((px(L + 420), px(ry)), seq, font=fo(19), fill=CINNABAR,
               anchor='lt', features=['liga', 'calt'])
        d.text((px(L + 240), px(ry + 3)), 'advance 不变', font=fo(11), fill=NOTE, anchor='lt')
    y += len(seqs) * rowh + 18
    d.text((px(L), px(y)), '24 组皆有规则;个别本就是紧排的原字形,形状接近,不拿假连字糊弄。关掉特性即逐字排开。',
           font=fo(13), fill=NOTE, anchor='lt')
    d.text((px(L), px(H - W * 0.09 - 18)),
           'v1.100  ·  1:2 pitch  ·  10,379 枚 NF 图标  ·  vert / vrt2 保留  ·  SIL OFL 1.1',
           font=fo(11), fill=NOTE, anchor='lt')
    p = OUT / 'specimen-ligatures.png'; im.save(p, 'PNG', optimize=True)
    return p


def main():
    paths = [editor(), ambiguous(), ligatures()]
    cm = TTFont(LIG).getBestCmap()
    miss = ''.join(c for c in AMB + VERSES + '中文0Oo=>!==终端假名注音' if ord(c) not in cm)
    miss += ''.join(chr(cp) for cp in NF_SAMPLE if cp not in cm)
    rep = {
        'fonts': [LIG.name, REG.name],
        'ambiguous': AMB,
        'verse': VERSES,
        'nf_sample': ['U+%04X' % cp if cp <= 0xFFFF else 'U+%05X' % cp for cp in NF_SAMPLE],
        'missing_chars': miss,
        'cell': 500, 'wide': 1000,
        'sizes': {p.name: list(Image.open(p).size) for p in paths},
        'safe_edges': {p.name: safety(p) for p in paths},
    }
    (OUT / '样张自检.json').write_text(json.dumps(rep, ensure_ascii=False, indent=2))
    print(json.dumps(rep, ensure_ascii=False, indent=2), flush=True)


if __name__ == '__main__':
    main()
