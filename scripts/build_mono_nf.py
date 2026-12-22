#!/usr/bin/env python3
"""汀鹭文楷 -> 等宽 NF 编程字体分支构建脚本.

以汀鹭文楷 TTF 为骨架,做三件事:
  1. 等宽化:所有非组合字形归到 1 cell 500 / 2 cell 1000,轮廓只在格内
     平移居中,不拉伸、不缩放、不改笔画;
  2. 补齐 Nerd Fonts 私用区图标 10,379 枚(来自一份 OFL 1.1 补丁字体),
     每枚恰好一格,cmap 加 format 12 子表容纳高位图标;
  3. 可选 162 组编程连字(复用 Mochi Mono 的形状生成代码,转成 TrueType
     二次曲线),挂 calt / liga。

版权行里的保留字名声明不再沿用,这一支名正言顺用回汀鹭一脉:
汀鹭臻楷等宽 / TingLuZhenKai Mono NF(连字版加 Lig)。

Usage:
    python3 build_mono_nf.py --src ../_tinglu --nf ../AnthropicMono-Regular-CJK-NF-Full.ttf --out ../_tinglu_mono_out/fonts
"""
import argparse
import os
import re
import sys

sys.path.insert(0, '/data/workspace/_mochi/build')

from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.pens.basePen import BasePen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
from fontTools.ttLib.tables._c_m_a_p import CmapSubtable
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
from fontTools.ttLib.tables import ttProgram

import build_ligature as bl

CELL = 500
WIDE = 1000
VERSION = '1.100'
FAMILY = {'nf': 'TingLuZhenKai Mono NF', 'lig': 'TingLuZhenKai Mono NF Lig'}
SUFFIX = {'nf': 'TingLuZhenKai-Mono-NF', 'lig': 'TingLuZhenKai-Mono-NF-Lig'}
CN_FAMILY = {'nf': '汀鹭臻楷等宽', 'lig': '汀鹭臻楷等宽 · 连字'}
PUA = lambda cp: 0xE000 <= cp <= 0xF8FF or 0xF0000 <= cp <= 0xFFFFD
FEA_SAFE = re.compile(r'^[A-Za-z_][A-Za-z0-9_.]*$')


class QuadToCubicPen(BasePen):
    """把 TrueType 二次轮廓精确转成三次,供连字形状代码借用原字形。"""

    def __init__(self, out):
        super().__init__(None)
        self.out = out

    def _moveTo(self, p): self.out.moveTo(p)
    def _lineTo(self, p): self.out.lineTo(p)
    def _curveToOne(self, p1, p2, p3): self.out.curveTo(p1, p2, p3)

    def _qCurveToOne(self, p1, p2):
        p0 = self._getCurrentPoint()
        c1 = (p0[0] + (2 / 3) * (p1[0] - p0[0]), p0[1] + (2 / 3) * (p1[1] - p0[1]))
        c2 = (p2[0] + (2 / 3) * (p1[0] - p2[0]), p2[1] + (2 / 3) * (p1[1] - p2[1]))
        self.out.curveTo(c1, c2, p2)

    def _closePath(self): self.out.closePath()
    def _endPath(self): self.out.endPath()


class CubicGlyphSet:
    """让 glyphSet 的 draw 输出三次曲线。"""

    class _D:
        def __init__(self, g): self.g = g
        def draw(self, pen, *a, **k): self.g.draw(QuadToCubicPen(pen), *a, **k)

    def __init__(self, font): self.gs = font.getGlyphSet()
    def __getitem__(self, name): return self._D(self.gs[name])


def translate(glyph, dx):
    """只平移 x,不改轮廓形状。"""
    if dx == 0:
        return
    if getattr(glyph, 'isComposite', lambda: False)():
        for comp in glyph.components:
            comp.x += dx
            if hasattr(comp, 'glyph'):
                pass
    elif glyph.numberOfContours > 0:
        glyph.coordinates = GlyphCoordinates([(x + dx, y) for x, y in glyph.coordinates])
    for attr in ('xMin', 'xMax'):
        if hasattr(glyph, attr) and getattr(glyph, attr) is not None:
            setattr(glyph, attr, getattr(glyph, attr) + dx)
    if hasattr(glyph, 'program') and glyph.program is not None:
        empty = ttProgram.Program()          # 平移后字形指令失准,换成空指令
        empty.fromBytecode(b'')
        glyph.program = empty


def nf_name(cp):
    return 'nf%05X' % cp if cp > 0xFFFF else 'nf%04X' % cp


def build_cmap(font, mapping):
    """重建 cmap:format 4 (3,1)/(0,3) + format 12 (3,10)/(0,4),保留原 UVS 表。"""
    old_uvs = [t for t in font['cmap'].tables if t.format == 14]
    t = type(font['cmap'])()
    t.tableVersion = 0
    t.tables = []
    bmp = {cp: g for cp, g in mapping.items() if cp <= 0xFFFF}
    for fmt, plat, enc, mp in ((4, 3, 1, bmp), (4, 0, 3, bmp),
                               (12, 3, 10, mapping), (12, 0, 4, mapping)):
        st = CmapSubtable.newSubtable(fmt)
        st.platformID, st.platEncID, st.language = plat, enc, 0
        st.cmap = dict(mp)
        t.tables.append(st)
    t.tables.extend(old_uvs)
    font['cmap'] = t


def shape_to_glyph(shape, width):
    """Shape 三次轮廓 -> TrueType 二次轮廓 Glyph。"""
    pen = TTGlyphPen(None)
    c2q = Cu2QuPen(pen, max_err=1.0, reverse_direction=True)
    for c in shape.contours:
        c2q.moveTo(c[0][1][0])
        for kind, p in c:
            if kind == 'L':
                c2q.lineTo(p[1])
            else:
                c2q.curveTo(p[1], p[2], p[3])
        c2q.closePath()
    return pen.glyph(), width, shape.xmin()


def build(base_path, nf_path, style, mode, out_dir):
    font = TTFont(base_path)
    nf = TTFont(nf_path)
    cm = font.getBestCmap()
    gl = font['glyf']
    hm = font['hmtx']
    order = list(font.getGlyphOrder())
    nfcm = nf.getBestCmap()
    nfgl = nf['glyf']
    nfhm = nf['hmtx']
    nf_pua = sorted(cp for cp in nfcm if PUA(cp))
    assert len(nf_pua) == 10379, len(nf_pua)
    vert_map = dict(font['GSUB'].table.LookupList.Lookup[0].SubTable[0].mapping)
    assert len(vert_map) == 31

    # ---------------------------------------------------------------- 1 等宽化
    new_cmap = dict(cm)
    moved = 0
    for g in order:
        old_w, lsb = hm[g][0], hm[g][1]
        new_w = WIDE if old_w >= 900 else (0 if old_w == 0 else CELL)
        dx = int(round((new_w - old_w) / 2.0))
        if dx:
            translate(gl[g], dx)
            moved += 1
        hm.metrics[g] = (new_w, lsb + dx)
    font['post'].isFixedPitch = 1
    font['OS/2'].panose.bProportion = 9
    print('  等宽化: %d 枚字形平移,步进只留 0 / %d / %d' % (moved, CELL, WIDE), flush=True)

    # ---------------------------------------------------------------- 2 NF 图标
    s = CELL / 1220.0                       # 源图标格宽 1220 @ UPM 2000
    for cp in nf_pua:
        gname = nf_name(cp)
        src = nfgl.glyphs[nfcm[cp]] if nfcm[cp] in nfgl.glyphs else nfgl[nfcm[cp]]
        pen = TTGlyphPen(None)
        src.draw(TransformPen(pen, (s, 0, 0, s, 0, 0)), nfgl)
        gl.glyphs[gname] = pen.glyph()
        hm.metrics[gname] = (CELL, int(round(nfhm[nfcm[cp]][1] * s)))
        new_cmap[cp] = gname
        order.append(gname)
    cover = len(set(cp for cp in cm if PUA(cp)) & set(nf_pua))
    print('  NF 图标 %d 枚 | 覆盖原私用区码位 %d 个' % (len(nf_pua), cover), flush=True)

    # ---------------------------------------------------------------- 3 连字
    ligs = {}
    if mode == 'lig':
        bl.CELL = CELL
        metrics = bl.measure(TTFont(base_path))
        ligs = bl.build_ligatures(metrics)
        # build_more_ligatures 需要原字体的 glyphSet 与 cmap(改动前的名字)
        srcfont = TTFont(base_path)
        ligs.update(bl.build_more_ligatures(metrics, CubicGlyphSet(srcfont), cm, set(ligs)))
        for seq, (gname, shape, width) in ligs.items():
            glyph, w, lsb = shape_to_glyph(shape, width)
            gl.glyphs[gname] = glyph
            hm.metrics[gname] = (w, lsb)
            order.append(gname)
        print('  连字 %d 组(三次转二次,精度 1 单位)' % len(ligs), flush=True)

    # ---------------------------------------------------------------- 4 表收尾
    font.setGlyphOrder(order)
    font['maxp'].numGlyphs = len(order)
    build_cmap(font, new_cmap)

    family = FAMILY[mode]
    ps = '%s-%s' % (family.replace(' ', ''), style)
    full = '%s %s' % (family, style)
    names = font['name']
    for nid, val in ((1, family), (2, style), (3, '%s;%s' % (VERSION, ps)),
                     (4, full), (5, 'Version ' + VERSION), (6, ps)):
        names.setName(val, nid, 3, 1, 0x409)
        names.setName(val, nid, 1, 0, 0)
    # 中文家族名
    cn = CN_FAMILY[mode]
    names.setName(cn, 1, 3, 1, 0x804)
    names.setName(style, 2, 3, 1, 0x804)
    names.setName('%s %s' % (cn, style), 4, 3, 1, 0x804)
    # name 表版权行(nameID 0 / 13)里的保留字名声明不再沿用,
    # 并移除商标字段;版权声明本身原样保留
    rfn = ", with Reserved Font Name '汀鹭文楷', 'TingLuWenKai'."
    names.names = [n for n in names.names if n.nameID != 7]
    for n in names.names:
        if n.nameID in (0, 13):
            v = n.toUnicode()
            if rfn in v:
                n.string = v.replace(rfn, '.').encode(n.getEncoding())
    desc = ('%s is a monospace programming typeface in the TingLuZhenKai '
            'family: 1 cell 500 / 2 cell 1000, 10,379 Nerd Fonts icons'
            % family + (' and 162 programming ligatures' if mode == 'lig' else '')
            + '. Licensed under SIL OFL 1.1.')
    names.setName(desc, 10, 3, 1, 0x409)

    if ligs:
        def gname(ch):
            n = cm[ord(ch)]
            if FEA_SAFE.match(n):
                return n
            return 'uni%04X' % ord(ch)
        seqs = sorted(ligs, key=lambda x: (-len(x), x))
        lines = ['languagesystem DFLT dflt;', 'languagesystem hani dflt;',
                 'languagesystem latn dflt;', 'lookup TINGLUZHENKAI_LIGS {']
        for seq in seqs:
            lines.append('  sub %s by %s;' % (' '.join(gname(c) for c in seq), ligs[seq][0]))
        lines += ['} TINGLUZHENKAI_LIGS;',
                  # 原字体的竖排标点替换,feaLib 会重建 GSUB,须一并写回
                  'lookup TINGLUZHENKAI_VERT {']
        for a, b in sorted(vert_map.items()):
            lines.append('  sub %s by %s;' % (a, b))
        lines += ['} TINGLUZHENKAI_VERT;',
                  'feature calt { lookup TINGLUZHENKAI_LIGS; } calt;',
                  'feature liga { lookup TINGLUZHENKAI_LIGS; } liga;',
                  'feature vert { lookup TINGLUZHENKAI_VERT; } vert;',
                  'feature vrt2 { lookup TINGLUZHENKAI_VERT; } vrt2;']
        addOpenTypeFeaturesFromString(font, '\n'.join(lines))

    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, '%s-%s.ttf' % (SUFFIX[mode], style))
    font.save(out)
    print('  => %s | %.2f MiB | %d 字形 | %d 码位'
          % (os.path.basename(out), os.path.getsize(out) / 1048576,
             len(order), len(new_cmap)), flush=True)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('--nf', required=True)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    for mode in ('nf', 'lig'):
        for style in ('Regular', 'Light'):
            print('=== %s / %s ===' % (mode, style), flush=True)
            build(os.path.join(a.src, 'TingLuWenKai-%s.ttf' % style),
                  a.nf, style, mode, a.out)


if __name__ == '__main__':
    main()
