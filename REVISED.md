# 修复版说明 / Revised edition notes

`v1.3.0` 另添两枚修复版字体 `TingLuWenKai-Revised-Regular.ttf` 与 `TingLuWenKai-Revised-Light.ttf`，各附 WOFF2；原两枚 `TingLuWenKai-Regular.ttf` / `TingLuWenKai-Light.ttf` 一个字节没动。字体内部版本 `Version 2.000`。

## 修了什么

**元数据与字重**：补齐 `name` 表 copyright、license 描述与 URL、版本、厂商、设计者等记录；Light 的 `usWeightClass` 由 400 改为 300；`fsSelection`、`achVendID`、`fsType`、`panose` 按两档字重分别填写。

**cmap 与度量**：新增 `(3,10) format 12` 子表，与两张 format 4 完全同构（29,063 码位），打通非 BMP 通道；删掉空的 `(0,5) format 14` UVS 子表。控制码位 U+0001–U+001F 共 31 个从 cmap 移除，新建 `space` 字形承载 U+0020 并设为半角 478；新建 `uniFFFD` 并映射 U+FFFD，`.notdef` 与 `uniFFFD` 都画成可见方框，缺字不再一片空白。`usFirstCharIndex` = 0x20，`usLastCharIndex` = 0xFFFD；`ulUnicodeRange`、`sTypoAscender/Descender`、winAscent/Descent、hhea 度量、`head.bbox` 全部重算。

**结构与特性**：新增 GPOS，基于轮廓左右白边自动生成 1,197 组拉丁字偶距（kern），两字重共用同一套值；补齐竖排 `vhea` / `vmtx` / `VORG`，与原有 GSUB `vert` / `vrt2` 配套；`GDEF.GlyphClassDef` 从 20 个字形扩展到全库 29,064 个；新增 `STAT`（wght 轴 300/400）与 `DSIG`；两字重 hmtx 统一，`lsb != xMin` 归零。

**明确未动**：UPM 1000 与 `indexToLocFormat` 保持；`post` 保留 2.0（29,064 个字形名是后续编辑与子集化的资产）；未重排 gid、未做 glyf 部件复合化、未做 fvar 可变字体。

## 姿态与字面

对 29,060 个有轮廓字形的每一个坐标点施加同一组变换，保持点数、轮廓数、点号与拓扑不变：

| 参数 | 值 | 作用 |
| --- | --- | --- |
| `MIDK` | 0.09 | 以字身中心做径向非线性收缩，内紧外松 |
| `SLOPE` | 0.038 | 全局横画上斜约 2.2° |
| `SHEAR` | 0.018 | 轻微右倾约 1.0° |
| `SX` / `SY` | 0.955 / 1.020 | 字面横向收窄、纵向略拉长 |
| `ORGANIC` | 3.0 | 对二次贝塞尔控制点注入确定性微弧 |

所有 advanceWidth 按 `SX` 同比缩放（全角 1000 → 955），保证字形与字距的相对布白不失真，得到一款窄长、带斜势、内紧外松的书写感楷体。

**改造边界**：程序化几何变换改变的是字面、重心、姿态与布白，不改变笔形细节；当前结果明显拉开整体气质，但不构成重新设计。想调整幅度，改 `font_patch.py` 顶部参数即可，建议配合预览图小步进行。

**Hinting 的取舍**：几何变换后 CVT 标准距离与水平/垂直轴必然失配，因此剥离全部字形指令并移除 `fpgm` / `prep` / `cvt `，`maxp` 指令相关字段归零，`gasp` 保留。代价是 Windows GDI 小字号质量下降；现代渲染（DirectWrite、浏览器、macOS、Android）使用自动 hinting，基本不受影响，字体同时减小约 8 MB。

## 验证

两枚均通过 19 张表往返编译；`numGlyphs` / `loca-1` / `glyphOrder` / `hmtx` / `post` 字形名数量全部为 29,064；`lsb != xMin` 与带指令字形数均为 0；cmap 三子表各 29,063 码位；两字重 `glyphOrder` / `cmap` / 全部 advanceWidth / GPOS kern 值完全一致；GSUB `vert` / `vrt2` 完好，GDEF / GPOS / STAT / DSIG / vhea / vmtx / VORG / gasp 均可解析。详见 `验证日志.txt`。

---

**English.** `v1.3.0` adds two revised fonts (plus WOFF2) while leaving the original TTFs untouched. Metadata, weight class, cmap (format 12 channel, half-width space, visible `.notdef`), metrics, GPOS kern, vertical metrics, GDEF, STAT and DSIG were completed; invalid hinting programs were stripped. A deterministic geometric transform tightens the centre frame, slopes horizontals ~2.2°, shears ~1°, narrows the face (full-width advance 1000 → 955) and adds subtle organic curvature. 29,064 glyphs, 29,063 codepoints; both weights share identical widths and kern values. Stroke-level details were not redrawn.
