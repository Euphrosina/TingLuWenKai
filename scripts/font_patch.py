# -*- coding: utf-8 -*-
"""TingLuWenKai 全量修复 + 风格差异化改造。

用法: python font_patch.py <in.ttf> <out.ttf> <Light|Regular> [--widths-from widths.json]
      python font_patch.py <in.ttf> <out.ttf> Regular --emit-widths widths.json
"""
import sys, os, json, math, io, unicodedata
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
from fontTools.ttLib.tables.ttProgram import Program
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.feaLib.builder import Builder
from fontTools.otlLib.builder import buildStatTable

# ---------------- 风格差异化参数 ----------------
CX, CY = 490.0, 380.0     # 字面中心（实测 CJK 字形中心约 485/366）
RX, RY = 500.0, 520.0     # 归一化半径尺度
MIDK   = 0.09             # 中宫收紧强度
SLOPE  = 0.038            # 横画上斜约 2.2°
SHEAR  = 0.018            # 轻微右倾约 1.0°
SX, SY = 0.955, 1.020     # 字面横向收窄、纵向略拉长
ORGANIC = 3.0             # 控制点书写感微扰（确定性哈希，可复现）
TARGET_GAP = 62           # kern 目标间隙（FUnit）

COPYRIGHT = ("Copyright 2026 TingLuWenKai Project. "
             "See name ID 13 for the license and name ID 14 for the license URL.")
LICENSE = "This Font Software is licensed under the SIL Open Font License, Version 1.1."
LICENSE_URL = "https://openfontlicense.org"
VENDOR = "TLWK"


def log(*a):
    print(*a, flush=True)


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


def strip_hinting(f):
    """几何变换后 CVT/指令必然失配，剥离字形指令与 fpgm/prep/cvt。"""
    glyf = f["glyf"]
    empty = Program()
    empty.fromBytecode(b"")
    n = 0
    for gn in f.getGlyphOrder():
        g = glyf[gn]
        if g.numberOfContours > 0:
            g.program = empty
            n += 1
    for tag in ("fpgm", "prep", "cvt "):
        if tag in f:
            del f[tag]
    mx = f["maxp"]
    for attr in ("maxZones", "maxTwilightPoints", "maxStorage", "maxFunctionDefs",
                 "maxInstructionDefs", "maxStackElements", "maxSizeOfInstructions",
                 "maxComponentElements"):
        if hasattr(mx, attr):
            setattr(mx, attr, 0)
    log("  hinting stripped: %d glyphs, fpgm/prep/cvt removed" % n)


def draw_boxes(glyf):
    pen = TTGlyphPen(None)
    pen.moveTo((60, -40)); pen.lineTo((940, -40)); pen.lineTo((940, 840)); pen.lineTo((60, 840)); pen.closePath()
    pen.moveTo((105, 5)); pen.lineTo((105, 795)); pen.lineTo((895, 795)); pen.lineTo((895, 5)); pen.closePath()
    g = pen.glyph()
    g.recalcBounds(glyf)
    glyf[".notdef"] = g
    glyf["uniFFFD"] = g
    log("  .notdef / uniFFFD drawn as visible boxes")


def rebuild_cmap(f):
    cm = f["cmap"]
    base = None
    for st in cm.tables:
        if st.format == 4:
            base = dict(st.cmap)
            break
    assert base is not None
    # 1) 控制码位（U+0001..U+001F）从 cmap 删除；U+0020 交给新 space 字形
    for cp in list(base):
        if cp < 0x20:
            del base[cp]
    base[0x20] = "space"
    base[0xFFFD] = "uniFFFD"
    # 2) 删空 format14 UVS，保留两张 format4，新增 (3,10) format12
    newtables = []
    for st in cm.tables:
        if st.format == 14:
            continue
        st.cmap = dict(base)
        newtables.append(st)
    from fontTools.ttLib.tables._c_m_a_p import CmapSubtable
    st12 = CmapSubtable.newSubtable(12)
    st12.platformID, st12.platEncID, st12.format, st12.language = 3, 10, 12, 0
    st12.cmap = dict(base)
    st12.reserved = 0
    newtables.append(st12)
    cm.tables = newtables
    cm.tableVersion = 0
    log("  cmap: %d subtables, %d codepoints, format12 added, UVS removed" %
        (len(newtables), len(base)))
    return base


def kern_pairs(f, cmap):
    """基于轮廓左右白边自动生成拉丁字偶距（两字重复用同一套值）。"""
    go = set(f.getGlyphOrder())
    hm = f["hmtx"].metrics
    glyf = f["glyf"]
    chars = [chr(c) for c in range(0x21, 0x7F) if chr(c).isalnum()]
    cand = {}
    for ch in chars:
        gn = cmap.get(ord(ch))
        if not gn or gn not in go:
            continue
        g = glyf[gn]
        if g.numberOfContours <= 0:
            continue
        aw, lsb = hm[gn]
        rgap = aw - lsb - (g.xMax - g.xMin)
        cand[gn] = (lsb, rgap)
    pairs = []
    for a, (_, rga) in cand.items():
        for b, (lgb, _) in cand.items():
            gap = rga + lgb
            if gap > TARGET_GAP + 24:
                pairs.append([a, b, -min(150, int(round(gap - TARGET_GAP)))])
    return pairs


def fea_from_pairs(pairs):
    lines = ["languagesystem DFLT dflt;", "languagesystem latn dflt;", "feature kern {"]
    lines += ["  pos %s %s %d;" % (a, b, k) for a, b, k in pairs]
    lines.append("} kern;")
    return "\n".join(lines) + "\n"


def main():
    inp, out, style = sys.argv[1], sys.argv[2], sys.argv[3]
    emit = "--emit-widths" in sys.argv
    widths_from = None
    if "--widths-from" in sys.argv:
        widths_from = sys.argv[sys.argv.index("--widths-from") + 1]
    log("== %s -> %s (%s)" % (os.path.basename(inp), os.path.basename(out), style))
    f = TTFont(inp)

    # ---- 1. glyphOrder: uni0001 -> space ----
    go = list(f.getGlyphOrder())
    assert "uni0001" in go and "space" not in go
    go[go.index("uni0001")] = "space"
    go.append("uniFFFD")       # 专门的 replacement character 字形（cmap 不可指向 gid 0）
    f.setGlyphOrder(go)
    log("  glyphOrder: uni0001 -> space, +uniFFFD = %d glyphs" % len(go))

    # ---- 2. 几何变换（字形轮廓）+ 剥离 hinting ----
    glyf = f["glyf"]
    for gid, gn in enumerate(go):
        if gn == "uniFFFD":
            continue          # 稍后由 draw_boxes 创建，不参与轮廓变换
        g = glyf[gn]
        if g.numberOfContours <= 0:
            continue
        coords = g.coordinates
        flags = g.flags
        ncoords = [transform_point(x, y, gid, i, not (flags[i] & 1))
                   for i, (x, y) in enumerate(coords)]
        g.coordinates = GlyphCoordinates(ncoords)
        g.recalcBounds(glyf)
    log("  glyf transformed: %d glyphs" % len(go))
    draw_boxes(glyf)
    strip_hinting(f)

    # ---- 3. cmap ----
    cmap = rebuild_cmap(f)

    # ---- 4. hmtx：统一两字重、按 SX 缩放、lsb 与轮廓同步 ----
    hm = f["hmtx"]
    ext = json.load(open(widths_from, encoding="utf-8")) if widths_from else None
    widths = {}
    for gn in go:
        aw, lsb = hm.metrics.get(gn, (1000, 0))
        if ext is not None:
            nw = ext[gn]
        else:
            nw = int(round(aw * SX))
            if gn == "space":
                nw = int(round(500 * SX))     # ASCII 空格改半角（原为全角 1000）
            if gn == ".notdef":
                nw = int(round(1000 * SX))
        g = glyf[gn]
        nlsb = g.xMin if g.numberOfContours > 0 else 0
        hm.metrics[gn] = (nw, nlsb)
        widths[gn] = nw
    if emit:
        json.dump(widths, open(sys.argv[sys.argv.index("--emit-widths") + 1], "w"), ensure_ascii=False)
        log("  widths emitted")
    log("  hmtx rebuilt: aw max=%d min=%d" % (max(widths.values()), min(widths.values())))

    # ---- 5. hhea / head / OS/2 度量 ----
    hh = f["hhea"]
    hh.recalc(f)
    hh.ascent, hh.descent, hh.lineGap = int(round(984 * SY)), -int(round(269 * SY)), 0
    hh.numberOfHMetrics = len(go)
    hd = f["head"]
    xs, ys = [], []
    for gn in go:
        g = glyf[gn]
        if g.numberOfContours > 0:
            xs += [g.xMin, g.xMax]; ys += [g.yMin, g.yMax]
    hd.xMin, hd.yMin, hd.xMax, hd.yMax = min(xs), min(ys), max(xs), max(ys)
    hd.flags = 0x0007
    hd.lowestRecPPEM = 7
    os2 = f["OS/2"]
    os2.usWeightClass = 300 if style == "Light" else 400
    os2.fsSelection = 0x0080 if style == "Light" else 0x00C0
    os2.fsType = 0
    os2.achVendID = VENDOR
    os2.usFirstCharIndex = 0x20
    os2.usLastCharIndex = max(cmap)
    os2.usWinAscent = int(round(984 * SY))
    os2.usWinDescent = int(round(269 * SY))
    os2.sTypoAscender = int(round(880 * SY))
    os2.sTypoDescender = -int(round(120 * SY))
    os2.sTypoLineGap = 0
    os2.sxHeight = int(round(480 * SY))
    os2.sCapHeight = int(round(660 * SY))
    # panose: 楷体 / 书写风 / 字重区分
    p = os2.panose
    for attr, val in [("bFamilyType", 2), ("bSerifStyle", 3), ("bWeight", 4 if style == "Light" else 5),
                      ("bProportion", 2), ("bContrast", 3), ("bStrokeVariation", 4),
                      ("bArmStyle", 3), ("bLetterForm", 3), ("bMidline", 2), ("bXHeight", 3)]:
        setattr(p, attr, val)
    os2.recalcUnicodeRanges(f)
    os2.recalcAvgCharWidth(f)
    os2.recalcCodePageRanges(f)
    log("  metrics: bbox=(%d,%d,%d,%d) winAsc/Desc=%d/%d wght=%d" %
        (hd.xMin, hd.yMin, hd.xMax, hd.yMax, os2.usWinAscent, os2.usWinDescent, os2.usWeightClass))
    log("  unicodeRanges = %s %s %s %s" % tuple(hex(x) for x in
        [os2.ulUnicodeRange1, os2.ulUnicodeRange2, os2.ulUnicodeRange3, os2.ulUnicodeRange4]))

    # ---- 6. name：License / Copyright / 厂商 / 中文记录 ----
    nm = f["name"]
    def setname(nid, s, lang=0x409):
        nm.setName(s, nid, 3, 1, lang)
        if lang == 0x409:
            nm.setName(s, nid, 1, 0, 0)   # Macintosh Roman (ASCII 安全)
    ps = "TingLuWenKai-%s" % style
    setname(0, COPYRIGHT)
    setname(0, "版权所有 2026 汀鹭文楷项目。许可见名称 ID 13，许可网址见名称 ID 14。", 0x804)
    setname(3, "2.000;%s;%s" % (VENDOR, ps))
    setname(4, "TingLuWenKai %s" % style)
    setname(5, "Version 2.000")
    setname(6, ps)
    setname(8, "TingLuWenKai Project")
    setname(9, "TingLuWenKai Project")
    setname(10, "A compact, slightly inclined Chinese Kai typeface with a tightened center frame.")
    setname(11, LICENSE_URL)
    setname(12, LICENSE_URL)
    setname(13, LICENSE)
    setname(14, LICENSE_URL)
    setname(13, "本字体软件依 SIL Open Font License 1.1 授权。", 0x804)
    setname(14, LICENSE_URL, 0x804)
    setname(16, "TingLuWenKai")
    setname(17, "Light" if style == "Light" else "Regular")
    setname(1, "汀鹭文楷", 0x804)
    setname(2, "轻" if style == "Light" else "常规", 0x804)
    setname(4, "汀鹭文楷 轻" if style == "Light" else "汀鹭文楷 常规", 0x804)
    setname(16, "汀鹭文楷", 0x804)
    setname(17, "轻" if style == "Light" else "常规", 0x804)
    log("  name: %d records" % len(nm.names))

    # ---- 7. 竖排 vhea / vmtx / VORG ----
    vhea = newTable("vhea")
    vhea.tableVersion = 0x00011000
    vhea.ascent, vhea.descent, vhea.lineGap = 500, -500, 0
    vhea.caretSlopeRise, vhea.caretSlopeRun, vhea.caretOffset = 0, 1, 0
    vhea.reserved0 = vhea.reserved1 = vhea.reserved2 = vhea.reserved3 = vhea.reserved4 = 0
    vhea.metricDataFormat = 0
    vhea.numberOfVMetrics = len(go)
    f["vhea"] = vhea
    vmtx = newTable("vmtx")
    vorg_y = os2.sTypoAscender
    vmtx.metrics = {}
    for gn in go:
        g = glyf[gn]
        ymax = g.yMax if g.numberOfContours > 0 else 0
        vmtx.metrics[gn] = (1000, int(vorg_y - ymax))
    f["vmtx"] = vmtx
    vhea.recalc(f)
    vorg = newTable("VORG")
    vorg.majorVersion, vorg.minorVersion = 1, 0
    vorg.defaultVertOriginY = vorg_y
    vorg.VOriginRecords = {}
    f["VORG"] = vorg
    log("  vertical metrics added (VORG.defaultVertOriginY=%d)" % vorg_y)

    # ---- 8. GDEF 类定义补全 ----
    rev = {}
    for cp, gn in cmap.items():
        rev.setdefault(gn, cp)
    cd = {}
    for gn in go:
        cp = rev.get(gn)
        cls = 1
        if cp is not None and 0x300 <= cp <= 0x36F and unicodedata.category(chr(cp)).startswith("M"):
            cls = 3
        elif gn in ("f_f", "f_f_i", "f_f_l", "fi", "fl"):
            cls = 2
        cd[gn] = cls
    log("  GDEF classdefs computed: %d glyphs" % len(cd))

    # ---- 9. GPOS kern（由 feaLib 生成） ----
    if "--kern-from" in sys.argv:
        pairs = json.load(open(sys.argv[sys.argv.index("--kern-from") + 1], encoding="utf-8"))
    else:
        pairs = kern_pairs(f, cmap)
    if "--emit-kern" in sys.argv:
        json.dump(pairs, open(sys.argv[sys.argv.index("--emit-kern") + 1], "w"))
    Builder(f, io.StringIO(fea_from_pairs(pairs))).build()
    log("  GPOS built: %d kern pairs" % len(pairs))

    # ---- 10. STAT / DSIG ----
    axes = [{"tag": "wght", "name": "Weight",
             "values": [{"value": 300, "name": "Light"},
                        {"value": 400, "name": "Regular", "flags": 0x2}]}]
    buildStatTable(f, axes, elidedFallbackName=2)
    dsig = newTable("DSIG")
    dsig.ulVersion, dsig.usFlag, dsig.usNumSigs, dsig.signatureRecords = 1, 0, 0, []
    f["DSIG"] = dsig
    log("  STAT + DSIG added")

    # ---- 10b. 恢复原有 GSUB(vert/vrt2)，并应用增强后的 GDEF ----
    import copy
    src = TTFont(inp, lazy=True)
    f["GSUB"] = copy.deepcopy(src["GSUB"])
    gdef = copy.deepcopy(src["GDEF"])
    gdef.table.GlyphClassDef.classDefs = cd
    f["GDEF"] = gdef
    log("  GSUB vert/vrt2 restored; GDEF classdefs applied (%d)" % len(cd))

    # ---- 11. maxp 重算 ----
    f["maxp"].recalc(f)
    f["hhea"].recalc(f)

    f.save(out)
    log("  SAVED %s (%d bytes)" % (out, os.path.getsize(out)))


if __name__ == "__main__":
    main()
