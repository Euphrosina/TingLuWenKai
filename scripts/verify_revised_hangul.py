#!/usr/bin/env python3
"""修复版韩文补全 逐项验收。"""
import json
import math
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.ttLib import TTFont

R = Path('/data/workspace')
BASE = R / '_tinglu_fix'
SRC = R / '_kai_hangul_sources'
OUT = R / '_tinglu_revised_hangul/fonts'
CX, CY, RX, RY = 490.0, 380.0, 500.0, 520.0
MIDK, SLOPE, SHEAR, SX, SY, ORGANIC = 0.09, 0.038, 0.018, 0.955, 1.020, 3.0
SH_S, SH_J = (17, 22), (-5, 33)
r = {'version': '1.3.0', 'fonts': {}, 'checks': []}


def chk(label, ok, detail=''):
    r['checks'].append({'check': label, 'pass': bool(ok), 'detail': detail})
    assert ok, label + ' ' + str(detail)


def hash2(gid, i, x, y):
    h = (gid * 1103515245 + i * 12345 + int(x) * 31 + int(y) * 17) & 0xFFFFFFFF
    a = ((h >> 8) & 0xFF) / 255.0 - 0.5
    b = ((h >> 16) & 0xFF) / 255.0 - 0.5
    return a * 2 * ORGANIC, b * 2 * ORGANIC


def tp(x, y, cp, i, off):
    dx, dy = x - CX, y - CY
    rr = math.hypot(dx / RX, dy / RY)
    s = 1.0 - MIDK * max(0.0, 1.0 - rr)
    x1, y1 = CX + dx * s, CY + dy * s
    y1 += SLOPE * (x1 - CX); x1 += SHEAR * (y1 - CY)
    x1 = CX + (x1 - CX) * SX; y1 = CY + (y1 - CY) * SY
    if off:
        ox, oy = hash2(cp, i, x, y)
        x1, y1 = x1 + ox, y1 + oy
    sh = SH_S if 0xAC00 <= cp <= 0xD7A3 else SH_J
    return round(x1) + sh[0], round(y1) + sh[1]


def coords(f, g):
    gl = f['glyf'][g]
    if gl.numberOfContours <= 0: return ()
    return (tuple(gl.coordinates), tuple(gl.flags), tuple(gl.endPtsOfContours),
            gl.numberOfContours)


for style in ('Regular', 'Light'):
    b = TTFont(str(BASE / ('TingLuWenKai-%s.ttf' % style)))
    g = TTFont(str(OUT / ('TingLuWenKai-Revised-Hangul-%s.ttf' % style)))
    s = TTFont(str(SRC / ('LXGWWenKaiKR-%s.ttf' % style)))
    bcm, gcm, scm = b.getBestCmap(), g.getBestCmap(), s.getBestCmap()

    chk(style + ' 原 cmap 指向逐码位一致', all(gcm[c] == v for c, v in bcm.items()))
    chk(style + ' 原字形轮廓逐点一致',
        all(coords(b, x) == coords(g, x) for x in b.getGlyphOrder()))
    chk(style + ' 原步进逐字形一致',
        all(b['hmtx'][x] == g['hmtx'][x] for x in b.getGlyphOrder()))
    for tag in ('hhea', 'GSUB', 'GPOS', 'STAT', 'DSIG', 'gasp', 'VORG'):
        chk(style + ' ' + tag + ' 表编译逐字节一致',
            b.getTableData(tag) == g.getTableData(tag))
    o2diff = [k for k in b['OS/2'].__dict__
              if k not in ('xAvgCharWidth', 'ulUnicodeRange2', 'panose')
              and getattr(b['OS/2'], k, None) != getattr(g['OS/2'], k, None)]
    chk(style + ' OS/2 panose 逐字段一致',
        b['OS/2'].panose.__dict__ == g['OS/2'].panose.__dict__)
    chk(style + ' OS/2 除覆盖位与平均宽度外逐字段一致', not o2diff, o2diff)
    chk(style + ' OS/2 覆盖位随新增区段重算',
        ((b['OS/2'].ulUnicodeRange2 ^ g['OS/2'].ulUnicodeRange2) & ~((1 << 24) | (1 << 20))) == 0)
    cps = [c for c in scm if 0xAC00 <= c <= 0xD7A3 or 0x3130 <= c <= 0x318F]
    chk(style + ' 新增韩文码位数', len(cps) == 11266, len(cps))
    chk(style + ' 新增韩文步进全为 955',
        all(g['hmtx'][gcm[c]][0] == 955 for c in cps))
    diffs = 0
    for c in cps:
        cs, ct = coords(s, scm[c]), coords(g, gcm[c])
        if cs == (): continue
        moved = tuple(tp(x, y, c, i, not (cs[1][i] & 1))
                      for i, (x, y) in enumerate(cs[0]))
        if (moved, cs[1], cs[2], cs[3]) != ct: diffs += 1
    chk(style + ' 韩文轮廓与源逐点一致（同款变换+平移）', diffs == 0, diffs)
    bs, gs = [], g.getGlyphSet()
    for c in [x for x in cps if 0xAC00 <= x <= 0xD7A3]:
        bp = BoundsPen(gs); gs[gcm[c]].draw(bp)
        if bp.bounds: bs.append(bp.bounds)
    cx = sum((x[0] + x[2]) / 2 for x in bs) / len(bs)
    cy = sum((x[1] + x[3]) / 2 for x in bs) / len(bs)
    chk(style + ' 音节字面中心对齐 (498,379)', abs(cx - 498) < 3 and abs(cy - 379) < 3,
        (round(cx, 1), round(cy, 1)))
    x0, y0 = min(x[0] for x in bs), min(x[1] for x in bs)
    x1, y1 = max(x[2] for x in bs), max(x[3] for x in bs)
    h = g['head']
    chk(style + ' 韩文 bbox 未越出全局边界',
        x0 >= h.xMin and y0 >= h.yMin and x1 <= h.xMax and y1 <= h.yMax,
        (x0, y0, x1, y1))
    chk(style + ' 竖排度量含新增字形',
        all(n in g['vmtx'].metrics for n in (gcm[c] for c in cps)))
    r['fonts'][style] = {
        'codepoints': len(gcm), 'glyphs': g['maxp'].numGlyphs,
        'new_hangul_codepoints': len(cps), 'advance': 955,
        'syllable_center': [round(cx, 1), round(cy, 1)],
        'hangul_bbox': [x0, y0, x1, y1],
        'family': g['name'].getDebugName(1), 'version': g['name'].getDebugName(5),
        'copyright': g['name'].getDebugName(0),
    }
    b.close(); g.close(); s.close()

p = R / '_tinglu_revised_hangul/验收台账.json'
p.write_text(json.dumps(r, ensure_ascii=False, indent=2) + '\n')
print('验收项', len(r['checks']), '| 通过', sum(x['pass'] for x in r['checks']))
print(json.dumps(r['fonts'], ensure_ascii=False, indent=2))
