#!/usr/bin/env python3
"""汀鹭文楷 · 韩文补全版构建。

以汀鹭文楷 Regular / Light 为底,补入一整套圆头韩文:
  * U+AC00-D7A3 预组合音节、U+1100-11FF Jamo、U+3130-318F 兼容 Jamo、
    U+A960-A97F 与 U+D7B0-D7FF Jamo 扩展 A / B;
  * 轮廓来自一套 SIL OFL 1.1 的几何圆化韩文字形(平切端面换半圆帽、
    近直角磨圆),端头与楷体中文的圆润收笔同量级,不会一方头配一圆头;
  * 等比缩放并在 1000 全角格内居中,步进统一 1000,与汉字同列;
  * 原 cmap 指向、全部汉字与西文轮廓、GSUB vert/vrt2、垂直度量、
    hinting 与版权声明一概不动。

Usage:
    python3 build_tinglu_hangul.py --src _tinglu \
      --hangul mono-repo/AnthropicMono-Regular-CJK-NF-Full-Lig-Soft.ttf \
      --out _tinglu_hangul/fonts
"""
import argparse
import json
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont

VERSION = '1.200'
FAMILY = 'TingLuWenKai Hangul'
CN_FAMILY = '汀鹭文楷 · 韩文'
PS_STEM = 'TingLuWenKaiHangul'

# 字面协调倍率：源韩文在 2440 格里，按楷体汉字的字面反推。
# 格宽倍率 1000/2440 = 0.40984 会让韩文小一圈，故取 0.47 等比放大后居中。
K = 0.47
# 让韩文 bbox 均值中心落到 (500, 380)，与汀鹭文楷汉字字面中心一致
SRC_CX, SRC_CY = 1225.0, 776.0
DX, DY = round(500 - SRC_CX * K), round(380 - SRC_CY * K)

HG_RANGES = ((0xAC00, 0xD7A3), (0x1100, 0x11FF), (0x3130, 0x318F),
             (0xA960, 0xA97F), (0xD7B0, 0xD7FF))
HG = lambda cp: any(a <= cp <= b for a, b in HG_RANGES)

COPYRIGHT = ('Copyright (c) 2026, 穗穗念 (QQ: 3633190269). '
             'Hangul glyphs: Noto Sans CJK / Source Han Sans (c) 2014-2022 Adobe, '
             'SIL OFL 1.1, geometrically rounded and scaled.')


def build(src_path, hangul_path, out_dir):
    f = TTFont(str(src_path))
    src = TTFont(str(hangul_path))
    style = 'Light' if 'Light' in src_path.name else 'Regular'

    cm = dict(f.getBestCmap())       # 拷贝：后面会原地更新子表 cmap
    hcm = dict(src.getBestCmap())
    hgl = src['glyf']
    gl = f['glyf']
    hm = f['hmtx']

    cps = sorted(c for c in hcm if HG(c))
    assert len(cps) > 11000, len(cps)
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
        name = 'uni%04X' % cp          # 全部在 BMP 内,不与原有字形名冲突
        assert name not in gl.glyphs and name not in names.values()
        pen = TTGlyphPen(None)
        hgl[g].draw(TransformPen(pen, (K, 0, 0, K, DX, DY)), hgl)
        new = pen.glyph()
        gl.glyphs[name] = new
        bp = BoundsPen(None)
        new.draw(bp, gl)
        b = bp.bounds or (0, 0, 0, 0)
        lsb = int(round(b[0]))
        hm.metrics[name] = (1000, lsb)
        order.append(name)
        names[g] = name
        new_map[cp] = name
        report.append({'cp': cp, 'glyph': name, 'bbox': b, 'advance': 1000})

    # cmap 两张 format 4 子表补入；format 14 不变
    for t in f['cmap'].tables:
        if t.format == 4 and (t.platformID, t.platEncID) in ((0, 3), (3, 1)):
            t.cmap.update(new_map)
    f.setGlyphOrder(order)
    f['maxp'].numGlyphs = len(order)

    # 名字与版权：保留作者声明并附上游署名，去掉保留字名声明
    ps = '%s-%s' % (PS_STEM, style)
    full = '%s %s' % (FAMILY, style)
    n = f['name']
    for nid, val in ((1, FAMILY), (2, style), (3, '%s;%s' % (VERSION, ps)),
                     (4, full), (5, 'Version ' + VERSION), (6, ps)):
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
        for attr in ('ascent', 'descent', 'sTypoAscender', 'sTypoDescender',
                     'usWinAscent', 'usWinDescent', 'unitsPerEm', 'yMin', 'yMax'):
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
    print('  %-38s 码位 %d -> %d | 字形 %d -> %d | 新增韩文码位 %d / 字形 %d | K %.2f 平移 (%d,%d)'
          % (dst.name, len(cm), len(g.getBestCmap()), base_glyphs,
             len(order), len(cps), len(names), K, DX, DY), flush=True)
    base.close()
    g.close()
    src.close()
    return {'file': dst.name, 'source': src_path.name, 'style': style,
            'family': FAMILY, 'cn_family': CN_FAMILY, 'version': VERSION,
            'scale': K, 'shift': (DX, DY),
            'new_codepoints': len(cps), 'new_glyphs': len(names),
            'total_codepoints': len(cm) + len(cps), 'total_glyphs': len(order),
            'bbox_samples': report[:3]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('--hangul', required=True)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    src = Path(a.src)
    res = []
    for p in sorted(src.glob('TingLuWenKai-*.ttf')):
        res.append(build(p, Path(a.hangul), out))
    (out.parent / '韩文台账.json').write_text(
        json.dumps(res, ensure_ascii=False, indent=2) + '\n')
    print('共 %d 枚' % len(res), flush=True)


if __name__ == '__main__':
    main()
