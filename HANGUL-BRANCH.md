# 韩文补全版 / Hangul branch notes

`v1.200` 在原两枚 TTF 之外，另添两枚：`TingLuWenKai-Hangul-Regular.ttf` 与 `TingLuWenKai-Hangul-Light.ttf`。原来的两枚一个字节没动，等宽那一支也没碰。

## 补了什么

| 区段 | 码位 |
| --- | --- |
| 预组合音节 U+AC00–D7A3 | 11,172 |
| Jamo U+1100–11FF、兼容 Jamo U+3130–318F、扩展 A U+A960–A97F、扩展 B U+D7B0–D7FF | 451 |
| 合计新增 | 11,623 码位 / 11,622 副轮廓 |

两枚都由 29,093 码位 / 29,063 字形变成 **40,716 码位 / 40,685 字形**；新增字形一律 `uniXXXX` 命名，步进统一 1000，与汉字同占一格。

## 为什么是圆头的韩文

楷体的收笔圆润，若拿方头黑体的韩文来配，一行里像一支毛笔忽然换了美工刀。这一支用的韩文轮廓，先在上游做过几何圆化：平切的笔画端面换成半圆帽，近直角磨成圆角，字腔、部件位置与笔画骨架照源保留。放进「한 鹭」并排看，端头是同一量级。

## 字面怎么对齐

源韩文在 UPM 2000、全角格 2440 的字体里。若硬按格宽比 `1000 / 2440 = 0.40984` 缩放，韩文会比楷体汉字小一圈。于是按汉字字面反推取 **0.47 等比缩放**，再平移 `(-76, 15)`，让韩文平均字面中心落到 `(500, 380)`，与「中」「文」一致；缩放后在 1000 全角格内居中，步进仍是 1000。

实测几个字的 bbox（单位 1/1000 em）：

| 字 | bbox |
| --- | --- |
| 中 | (186, -79, 817, 826) |
| 文 | (105, 7, 948, 784) |
| 가 | (111, -99, 907, 845) |
| 한 | (75, -40, 903, 844) |
| 글 | (73, -49, 889, 768) |

## 实测验收

- 原有 29,063 枚字形的轮廓、步进与 hinting 指令逐项一致，差异 0
- 原有 29,093 个 cmap 指向零变化；`hhea`、`OS/2`、`fpgm`、`prep`、`cvt `、`gasp`、`GDEF`、`GSUB` 八张表逐字节一致
- `vert` / `vrt2` 的 31 组竖排标点替换、垂直度量 984 / -269、UPM 1000、`isFixedPitch` 相关字段全部沿用
- 11,623 个新增码位的步进只有 1000 一个值；bbox 越界 0；空轮廓 3 枚（Jamo 填充位本就无笔画）
- cmap 仍是两张 format 4 子表各 40,716 条，外加一张空的 format 14
- 三张样张四边 9% 安全区逐像素核过，墨迹 0 越界；缺字 0

## 诚实的边界

- 韩文骨架只有一档，Regular 与 Light 共用；两枚的差别在中文与西文的笔画轻重，韩文不跟着变细
- 没有 Jamo 组合用的 GSUB 规则；字母按全角占位，靠预组合音节显示韩文，不靠输入法现场拼
- `vert` / `vrt2` 覆盖的是原有竖排标点，韩文竖排要手动排；横排不受影响
- 扩展 B、Hangul 之外的其他文字仍未补；私用区那 80 个码位照旧
- 圆头来自几何圆化，不是另找了一套天生圆体的韩文字库；笔画骨架与字腔比例仍是原样

## 复现

```bash
pip install fonttools pillow
python3 scripts/build_tinglu_hangul.py \
  --src ../_tinglu \
  --hangul /path/to/rounded-hangul-OFL.ttf \
  --out ../_tinglu_hangul/fonts
python3 scripts/render_tinglu_hangul_specimens.py
```

`build_tinglu_hangul.py` 里的 `K`、`SRC_CX`、`SRC_CY` 决定倍率与居中位置。样张自检结果写在 `specimens/样张自检.json`。

---

**English.** `v1.200` adds two Hangul-covered fonts, `TingLuWenKai Hangul` Regular and Light, without touching the original TTFs or the monospace branch. 11,623 codepoints / 11,622 outlines were added: 11,172 precomposed syllables U+AC00–D7A3 plus 451 Jamo and extensions, all at full-width advance 1000. The Hangul outlines are geometrically rounded (semicircular stroke caps and softened corners) so their terminals match the Kai-style Chinese. Outlines are scaled by 0.47, re-centred in the 1000-unit cell and shifted by (-76, 15) to match the Chinese face. Originally 29,093 codepoints / 29,063 glyphs; now 40,716 / 40,685. All original outlines, metrics, hinting and GSUB features are unchanged. The Hangul skeleton is shared by both weights, and no Jamo composition GSUB is included.
