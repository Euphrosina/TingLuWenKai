#!/usr/bin/env python3
"""汀鹭文楷 · 韩文补全版 v1.2.1 构建（硬笔楷书笔意）。

以汀鹭文楷 Regular / Light 为底，补入同一路笔意的韩文：
  * 源为 LXGW WenKai KR（Klee One 硬笔楷书一脉，SIL OFL 1.1），
    Regular 配 Regular、Light 配 Light，两档字重各有各的骨架；
  * 11,172 枚预组合音节 U+AC00–D7A3 与 94 枚兼容 Jamo U+3130–318F；
  * 两路源与基底同为 UPM 1000、全角步进 1000，轮廓一律不缩放、不拉伸，
    只按字面中心平移：音节 (19, 26)、兼容 Jamo (-4, 34)，
    两者的字面中心都落到汀鹭汉字平均字面中心 (499, 379)；
  * 原 cmap 指向、全部汉字与西文轮廓、GSUB vert/vrt2、垂直度量、
    hinting 与作者署名一概不动。

Usage:
    python3 build_tinglu_hangul_121.py \
      --src _tinglu --sources _kai_hangul_sources --out _tinglu_hangul/fonts
"""
import argparse
import json
from copy import deepcopy
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables.ttProgram import Program

VERSION = '1.201'
FAMILY = 'TingLuWenKai Hangul'
CN_FAMILY = '汀鹭文楷 · 韩文'
PS_STEM = 'TingLuWenKaiHangul'

# 汀鹭汉字平均字面 857 × 849、中心 (499, 379)。
# LXGW WenKai KR 音节字面中心 (480, 353)、兼容 Jamo (503, 345)，
# 两档字重的字面中心相同，故各自只需一次平移。
SHIFT_SYLLABLE = (19, 26)
SHIFT_JAMO = (-4, 34)
SYLLABLE = (0xAC00, 0xD7A3)
COMPAT_JAMO = (0x3130, 0x318F)
HG = lambda cp: SYLLABLE[0] <= cp <= SYLLABLE[1] or COMPAT_JAMO[0] <= cp <= COMPAT_JAMO[1]

COPYRIGHT = ('Copyright (c) 2026, 穗穗念 (QQ: 3633190269). '
             'Hangul portions: Copyright 2025-2026 LXGW '
             '(https://github.com/lxgw/LxgwWenkaiKR); '
             'Copyright 2020 The Klee Project Authors '
             '(https://github.com/fontworks-fonts/Klee). '
             'SIL Open Font License 1.1; re-centred only.')


def build(src_path, hangul_path, out_dir):
    f = TTFont(str(src_path))
    f.recalcTimestamp = False
    src = TTFont(str(hangul_path))
    style = 'Light' if 'Light' in src_path.name else 'Regular'

    cm = dict(f.getBestCmap())
    hcm = dict(src.getBestCmap())
    hgl = src['glyf']
    gl = f['glyf']
    hm = f['hmtx']

    cps = sorted(c for c in hcm if HG(c))
    assert len(cps) == 11266, len(cps)
    assert not (set(cps) & set(cm)), '与原有码位冲突'

    order = list(f.getGlyphOrder())
    names = {}
    new_map = {}
    report = []
    for cp in cps:
        g = hcm[cp]
        if g in names:
            new_map[cp] = names[g]
            continue
        name = 'uni%04X' % cp          # 全部在 BMP 内
        assert name not in gl.glyphs and name not in names.values()
        dx, dy = SHIFT_SYLLABLE if SYLLABLE[0] <= cp <= SYLLABLE[1] else SHIFT_JAMO
        # 直接深拷贝后平移坐标：轮廓数、点序与 flags 全保留，
        # 连上游的退化单点轮廓也不被重绘丢掉。
        new = deepcopy(hgl[g])
        assert not new.isComposite(), '源韩文不应有复合字形'
        if new.numberOfContours > 0:
            new.coordinates.translate((dx, dy))
        new.program = Program()          # 平移后清掉源 hinting，交给渲染引擎
        new.program.fromBytecode(b'')
        gl.glyphs[name] = new
        if new.numberOfContours > 0:
            new.recalcBounds(gl)
        bp = BoundsPen(None)
        new.draw(bp, gl)
        b = bp.bounds or (0, 0, 0, 0)
        hm.metrics[name] = (1000, new.xMin if new.numberOfContours > 0 else 0)
        order.append(name)
        names[g] = name
        new_map[cp] = name
        report.append({'cp': cp, 'glyph': name, 'shift': (dx, dy),
                       'bbox': b, 'advance': 1000})

    for t in f['cmap'].tables:
        if t.format == 4 and (t.platformID, t.platEncID) in ((0, 3), (3, 1)):
            t.cmap.update(new_map)
    f.setGlyphOrder(order)
    f['maxp'].numGlyphs = len(order)

    ps = '%s-%s' % (PS_STEM, style)
    n = f['name']
    for nid, val in ((1, FAMILY), (2, style), (3, '%s;%s' % (VERSION, ps)),
                     (4, '%s %s' % (FAMILY, style)),
                     (5, 'Version ' + VERSION), (6, ps)):
        n.setName(val, nid, 3, 1, 0x409)
        n.setName(val, nid, 1, 0, 0)
    n.setName(CN_FAMILY, 1, 3, 1, 0x804)
    n.setName(style, 2, 3, 1, 0x804)
    n.setName('%s %s' % (CN_FAMILY, style), 4, 3, 1, 0x804)
    n.setName(COPYRIGHT, 0, 3, 1, 0x409)

    dst = out_dir / ('TingLuWenKai-Hangul-%s.ttf' % style)
    f.save(str(dst))
    f.close()

    # 回读验收
    base = TTFont(str(src_path))
    base_feats = [r.FeatureTag for r in base['GSUB'].table.FeatureList.FeatureRecord]
    base_glyphs = len(base.getGlyphOrder())
    base_metrics = {}
    for key in ('head', 'hhea', 'OS/2'):
        for attr in ('ascent', 'descent', 'lineGap', 'sTypoAscender',
                     'sTypoDescender', 'sTypoLineGap', 'usWinAscent',
                     'usWinDescent', 'unitsPerEm', 'xMin', 'yMin', 'xMax', 'yMax'):
            if hasattr(base[key], attr):
                base_metrics[(key, attr)] = getattr(base[key], attr)
    g = TTFont(str(dst))
    assert len(g.getBestCmap()) == len(cm) + len(cps)
    assert all(g.getBestCmap()[c] == v for c, v in cm.items()), '原有 cmap 被改动'
    assert all(g.getBestCmap()[c] == v for c, v in new_map.items())
    assert g['maxp'].numGlyphs == len(order)
    assert sorted({g['hmtx'][x][0] for x in new_map.values()}) == [1000]
    assert [r.FeatureTag for r in g['GSUB'].table.FeatureList.FeatureRecord] == base_feats
    for (key, attr), v in base_metrics.items():
        assert getattr(g[key], attr) == v, (key, attr)
    print('  %-38s 码位 %d -> %d | 字形 %d -> %d | 新增韩文 %d 码位 / %d 字形 | 不缩放，平移 %s %s'
          % (dst.name, len(cm), len(g.getBestCmap()), base_glyphs, len(order),
             len(cps), len(names), SHIFT_SYLLABLE, SHIFT_JAMO), flush=True)
    g.close()
    base.close()
    src.close()
    return {'file': dst.name, 'base': src_path.name, 'hangul_source': hangul_path.name,
            'style': style, 'family': FAMILY, 'cn_family': CN_FAMILY,
            'version': VERSION, 'scale': 1.0,
            'shift_syllable': SHIFT_SYLLABLE, 'shift_jamo': SHIFT_JAMO,
            'new_codepoints': len(cps), 'new_glyphs': len(names),
            'total_codepoints': len(cm) + len(cps), 'total_glyphs': len(order),
            'samples': report[:3]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('--sources', required=True)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    src, sources = Path(a.src), Path(a.sources)
    res = []
    for p in sorted(src.glob('TingLuWenKai-*.ttf')):
        style = 'Light' if 'Light' in p.name else 'Regular'
        h = sources / ('LXGWWenKaiKR-%s.ttf' % style)
        assert h.exists(), h
        res.append(build(p, h, out))
    (out.parent / '韩文台账.json').write_text(
        json.dumps(res, ensure_ascii=False, indent=2) + '\n')
    print('共 %d 枚' % len(res), flush=True)


if __name__ == '__main__':
    main()
