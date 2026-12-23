# -*- coding: utf-8 -*-
import os, sys, json, hashlib
from collections import Counter
from fontTools.ttLib import TTFont

A = "/data/workspace/out/TingLuWenKai-Regular.ttf"
B = "/data/workspace/out/TingLuWenKai-Light.ttf"
SRC = "/data/inputs/TingLuWenKai-Regular.txt"
out = []
def p(*a):
    s = " ".join(str(x) for x in a)
    out.append(s); print(s, flush=True)

def check(path):
    f = TTFont(path)
    p("=" * 72)
    p("FILE", os.path.basename(path), os.path.getsize(path))
    tabs = sorted(f.reader.tables)
    p("TABLES(%d): %s" % (len(tabs), ", ".join(tabs)))
    p("sfnt", f.sfntVersion, "UPM", f["head"].unitsPerEm,
      "locFmt", f["head"].indexToLocFormat, "flags", hex(f["head"].flags))
    mx, hh, o = f["maxp"], f["hhea"], f["OS/2"]
    p("maxp numGlyphs", mx.numGlyphs, "ver", hex(mx.tableVersion),
      "maxSizeOfInstructions", mx.maxSizeOfInstructions)
    p("hhea nHMetrics", hh.numberOfHMetrics, "asc/desc/gap", hh.ascent, hh.descent, hh.lineGap,
      "advMax", hh.advanceWidthMax, "minLSB", hh.minLeftSideBearing)
    p("OS/2 wght", o.usWeightClass, "fsSel", hex(o.fsSelection), "fsType", hex(o.fsType),
      "vend", o.achVendID, "first/last", hex(o.usFirstCharIndex), hex(o.usLastCharIndex))
    p("OS/2 typo", o.sTypoAscender, o.sTypoDescender, o.sTypoLineGap,
      "win", o.usWinAscent, o.usWinDescent, "x/cap", o.sxHeight, o.sCapHeight)
    p("OS/2 ranges", *[hex(x) for x in (o.ulUnicodeRange1, o.ulUnicodeRange2,
                                          o.ulUnicodeRange3, o.ulUnicodeRange4)])
    p("panose", [getattr(o.panose, a) for a in ("bFamilyType","bSerifStyle","bWeight","bProportion","bContrast")])
    nm = f["name"]
    for nid in (0, 1, 2, 3, 5, 8, 10, 13, 14, 16, 17):
        recs = [(hex(r.langID), r.toUnicode()[:110]) for r in nm.names if r.nameID == nid and r.platformID == 3]
        p("  name", nid, recs)
    cm = f["cmap"]
    for st in cm.tables:
        p("  cmap p%d/e%d/f%d n=%d" % (st.platformID, st.platEncID, st.format, len(st.cmap)))
    best = cm.getBestCmap()
    for cp in (0x0, 0x1, 0xD, 0x20, 0xFFFD, 0x4E00, 0xE864, 0xFFEE):
        p("  U+%04X -> %r" % (cp, best.get(cp)))
    p("  mapped", len(best), "max", hex(max(best)))
    go = f.getGlyphOrder()
    gl, hm, lo = f["glyf"], f["hmtx"], f["loca"]
    p("CONSISTENCY numGlyphs/loca-1/glyphOrder/hmtx/postNames",
      mx.numGlyphs, len(lo)-1, len(go), len(hm.metrics),
      len(f["post"].glyphOrder) if hasattr(f["post"], "glyphOrder") else "post fmt %s" % f["post"].formatType)
    bad = [(gn, hm.metrics[gn][1], gl[gn].xMin) for gn in go
           if gl[gn].numberOfContours > 0 and hm.metrics[gn][1] != gl[gn].xMin]
    p("lsb != xMin count", len(bad), bad[:5])
    instr = sum(1 for gn in go if gl[gn].numberOfContours > 0 and getattr(gl[gn], "program", None))
    p("glyphs with instructions", instr)
    p("space width", hm.metrics["space"][0], "notdef width", hm.metrics[".notdef"][0],
      "notdef contours", gl[".notdef"].numberOfContours)
    # 额外表
    for t in ("GPOS", "GSUB", "GDEF", "STAT", "DSIG", "vhea", "vmtx", "VORG", "gasp"):
        if t in f:
            extra = ""
            if t == "GPOS":
                extra = "features=%s lookups=%d" % ([r.FeatureTag for r in f[t].table.FeatureList.FeatureRecord],
                                                     len(f[t].table.LookupList.Lookup))
            if t == "GSUB":
                extra = "features=%s" % [r.FeatureTag for r in f[t].table.FeatureList.FeatureRecord]
            if t == "STAT":
                extra = "axes=%s" % [a.AxisTag for a in f[t].table.DesignAxisRecord.Axis]
            if t == "VORG":
                extra = "defaultVertOriginY=%d" % f[t].defaultVertOriginY
            if t == "vhea":
                extra = "nVMetrics=%d asc/desc=%d/%d" % (f[t].numberOfVMetrics, f[t].ascent, f[t].descent)
            p("  EXTRA", t, f.reader.tables[t].length, extra)
    # 往返编译验证
    import tempfile
    tmp = os.path.join(tempfile.gettempdir(), "roundtrip.ttf")
    f.save(tmp)
    f2 = TTFont(tmp)
    p("  ROUNDTRIP OK, tables", len(f2.reader.tables))
    os.remove(tmp)
    return f

fa, fb = check(A), check(B)
p("=" * 72)
p("CROSS CHECK")
ga, gb = fa.getGlyphOrder(), fb.getGlyphOrder()
p("glyphOrder identical", ga == gb)
ha, hb = fa["hmtx"].metrics, fb["hmtx"].metrics
p("advanceWidth identical among all glyphs", all(ha[g][0] == hb[g][0] for g in ga))
ca = fa["cmap"].getBestCmap(); cb = fb["cmap"].getBestCmap()
p("cmap identical", ca == cb)
pa = [r.FeatureTag for r in fa["GPOS"].table.FeatureList.FeatureRecord]
pb = [r.FeatureTag for r in fb["GPOS"].table.FeatureList.FeatureRecord]
p("GPOS features", pa, pb)
# 变换幅度量化（对比原字体）
fs = TTFont(SRC, lazy=True)
p("TRANSFORM SAMPLE (bbox before -> after, Regular)")
for gn in ["uni4E8C", "uni6587", "uni6977", "uni570B", "uni9DA0", "uni6C34", "A"]:
    g0, g1 = fs["glyf"][gn], fa["glyf"][gn]
    p("  %-10s %s -> %s" % (gn, (g0.xMin,g0.yMin,g0.xMax,g0.yMax),
                            (g1.xMin,g1.yMin,g1.xMax,g1.yMax)))
open("/data/workspace/verify_report.txt","w",encoding="utf-8").write("\n".join(out))
