#!/usr/bin/env python3
"""修复版汀鹭文楷 · 楷书韩文补全构建（v1.3.0）。

以修复版 TingLuWenKai Regular / Light 为底，补入 LXGW WenKai KR
（Klee One 硬笔楷书一脉）的谚文，Regular 配 Regular、Light 配 Light。

韩文轮廓施加与修复版完全同款的姿态变换（中宫收紧、横画上斜、
轻微右倾、字面收窄、控制点微弧），再按字面中心平移到 (498, 379)，
与修复版汉字平均字面中心一致；步进统一 955，与汉字同占一格。

原有 cmap 指向、全部汉字与西文轮廓、GPOS kern、GSUB vert/vrt2、
GDEF、STAT、竖排度量与许可字段一概不动。

Usage:
    python3 build_revised_hangul.py --base _tinglu_fix \
      --sources _kai_hangul_sources --out _tinglu_revised_hangul/fonts
"""
import argparse
import json
import math
from copy import deepcopy
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
from fontTools.ttLib.tables.ttProgram import Program

VERSION = '2.000'
FAMILY = 'TingLuWenKai Revised Hangul'
CN_FAMILY = '汀鹭文楷 · 修复韩文版'
PS_STEM = 'TingLuWenKaiRevisedHangul'
ADV = 955

# 与修复版同款的姿态参数
CX, CY, RX, RY = 490.0, 380.0, 500.0, 520.0
MIDK, SLOPE, SHEAR, SX, SY, ORGANIC = 0.09, 0.038, 0.018, 0.955, 1.020, 3.0
# 修复版汉字平均字面中心 (498, 379)；据实测字面中心校准平移量
SHIFT_SYLLABLE = (17, 22)
SHIFT_JAMO = (-5, 33)
SYLLABLE = (0xAC00, 0xD7A3)
COMPAT_JAMO = (0x3130, 0x318F)
HG = lambda cp: SYLLABLE[0] <= cp <= SYLLABLE[1] or COMPAT_JAMO[0] <= cp <= COMPAT_JAMO[1]

COPYRIGHT_EN = ('Copyright 2026 TingLuWenKai Project. '
                'Hangul portions: Copyright 2025-2026 LXGW '
                '(https://github.com/lxgw/LxgwWenkaiKR); '
                'Copyright 2020 The Klee Project Authors '
                '(https://github.com/fontworks-fonts/Klee). '
                'SIL Open Font License 1.1; transformed and re-centred. '
                'See name ID 13 for the license and name ID 14 for the license URL.')
COPYRIGHT_ZH = ('版权所有 2026 汀鹭文楷项目。韩文部分：Copyright 2025-2026 LXGW；'
                'Copyright 2020 The Klee Project Authors。'
                '依 SIL Open Font License 1.1 授权；经姿态变换与字面居中。'
                '许可见名称 ID 13，许可网址见名称 ID 14。')


def hash2(gid, i, x, y):
    h = (gid * 1103515245 + i * 12345 + int(x) * 31 + int(y) * 17) & 0xFFFFFFFF
    a = ((h >> 8) & 0xFF) / 255.0 - 0.5
    b = ((h >> 16) & 0xFF) / 255.0 - 0.5
    return a * 2 * ORGANIC, b * 2 * ORGANIC


def transform_point(x, y, gid, i, offcurve):
    dx, dy = x - CX, y - CY
    r = math.hypot(dx / RX, dy / RY)
    s = 1.0 - MIDK * max(0.0, 1.0 - r)
    x1, y1 = CX + dx * s, CY + dy * s
    y1 += SLOPE * (x1 - CX)
    x1 += SHEAR * (y1 - CY)
    x1 = CX + (x1 - CX) * SX
    y1 = CY + (y1 - CY) * SY
    if offcurve:
        ox, oy = hash2(gid, i, x, y)
        x1, y1 = x1 + ox, y1 + oy
    return int(round(x1)), int(round(y1))


def build(base_path, hangul_path, out_dir):
    f = TTFont(str(base_path))
    f.recalcTimestamp = False
    src = TTFont(str(hangul_path))
    style = 'Light' if 'Light' in base_path.name else 'Regular'

    cm = dict(f.getBestCmap())
    hcm = dict(src.getBestCmap())
    hgl, gl, hm = src['glyf'], f['glyf'], f['hmtx']
    start_gid = len(f.getGlyphOrder())

    cps = sorted(c for c in hcm if HG(c))
    assert len(cps) == 11266, len(cps)
    assert not (set(cps) & set(cm)), '与原有码位冲突'

    order = list(f.getGlyphOrder())
    new_map, report, new_names = {}, [], []
    for cp in cps:
        g = hcm[cp]
        name = 'uni%04X' % cp
        assert name not in gl.glyphs
        new = deepcopy(hgl[g])
        assert not new.isComposite()
        if new.numberOfContours > 0:
            coords, flags = new.coordinates, new.flags
            gid = start_gid + len(new_names)
            nc = [transform_point(x, y, cp, i, not (flags[i] & 1))
                  for i, (x, y) in enumerate(coords)]
            dx, dy = SHIFT_SYLLABLE if SYLLABLE[0] <= cp <= SYLLABLE[1] else SHIFT_JAMO
            new.coordinates = GlyphCoordinates([(x + dx, y + dy) for x, y in nc])
            new.recalcBounds(gl)
            new.program = Program()
            new.program.fromBytecode(b'')
        gl.glyphs[name] = new
        bp = BoundsPen(None)
        new.draw(bp, gl)
        b = bp.bounds or (0, 0, 0, 0)
        hm.metrics[name] = (ADV, new.xMin if new.numberOfContours > 0 else 0)
        f['vmtx'].metrics[name] = (1000, int(f['OS/2'].sTypoAscender -
                                             (new.yMax if new.numberOfContours > 0 else 0)))
        if 'GDEF' in f and f['GDEF'].table.GlyphClassDef is not None:
            f['GDEF'].table.GlyphClassDef.classDefs[name] = 1
        order.append(name)
        new_names.append(name)
        new_map[cp] = name
        report.append({'cp': cp, 'glyph': name, 'bbox': b, 'advance': ADV})

    for t in f['cmap'].tables:
        if t.format in (4, 12):
            t.cmap.update(new_map)
    f.setGlyphOrder(order)
    f['maxp'].numGlyphs = len(order)
    f['OS/2'].recalcUnicodeRanges(f)
    f['OS/2'].recalcAvgCharWidth(f)

    ps = '%s-%s' % (PS_STEM, style)
    n = f['name']
    def setname(nid, s, lang=0x409):
        n.setName(s, nid, 3, 1, lang)
        if lang == 0x409:
            n.setName(s, nid, 1, 0, 0)
    for nid, val in ((1, FAMILY), (2, style), (3, '2.000;TLWK;' + ps),
                     (4, '%s %s' % (FAMILY, style)), (5, 'Version ' + VERSION),
                     (6, ps), (16, FAMILY), (17, style)):
        setname(nid, val)
    setname(0, COPYRIGHT_EN); setname(0, COPYRIGHT_ZH, 0x804)
    setname(1, CN_FAMILY, 0x804)
    setname(2, '轻' if style == 'Light' else '常规', 0x804)
    setname(4, '%s %s' % (CN_FAMILY, '轻' if style == 'Light' else '常规'), 0x804)
    setname(16, CN_FAMILY, 0x804)
    setname(17, '轻' if style == 'Light' else '常规', 0x804)

    dst = out_dir / ('TingLuWenKai-Revised-Hangul-%s.ttf' % style)
    f.save(str(dst))
    f.close()

    base = TTFont(str(base_path))
    base_feats = [r.FeatureTag for r in base['GSUB'].table.FeatureList.FeatureRecord]
    g = TTFont(str(dst))
    assert len(g.getBestCmap()) == len(cm) + len(cps)
    assert all(g.getBestCmap()[c] == v for c, v in cm.items()), '原有 cmap 被改动'
    assert all(g.getBestCmap()[c] == v for c, v in new_map.items())
    assert g['maxp'].numGlyphs == len(order)
    assert sorted({g['hmtx'][x][0] for x in new_map.values()}) == [ADV]
    assert [r.FeatureTag for r in g['GSUB'].table.FeatureList.FeatureRecord] == base_feats
    for tag in ('hhea', 'GSUB', 'GPOS', 'STAT', 'DSIG', 'gasp', 'VORG'):
        assert base.getTableData(tag) == g.getTableData(tag), tag
    print('  %-42s 码位 %d -> %d | 字形 %d -> %d | 新增韩文 %d | 步进 %d'
          % (dst.name, len(cm), len(g.getBestCmap()), len(base.getGlyphOrder()),
             len(order), len(cps), ADV), flush=True)
    g.close(); base.close(); src.close()
    return {'file': dst.name, 'base': base_path.name, 'hangul_source': hangul_path.name,
            'style': style, 'family': FAMILY, 'cn_family': CN_FAMILY,
            'version': VERSION, 'advance': ADV,
            'shift_syllable': SHIFT_SYLLABLE, 'shift_jamo': SHIFT_JAMO,
            'new_codepoints': len(cps), 'new_glyphs': len(new_names),
            'total_codepoints': len(cm) + len(cps), 'total_glyphs': len(order)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--base', required=True)
    ap.add_argument('--sources', required=True)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    base, sources = Path(a.base), Path(a.sources)
    res = []
    for p in sorted(base.glob('TingLuWenKai-*.ttf')):
        style = 'Light' if 'Light' in p.name else 'Regular'
        h = sources / ('LXGWWenKaiKR-%s.ttf' % style)
        assert h.exists(), h
        res.append(build(p, h, out))
    (out.parent / '韩文台账.json').write_text(json.dumps(res, ensure_ascii=False, indent=2) + '\n')
    print('共 %d 枚' % len(res), flush=True)


if __name__ == '__main__':
    main()
