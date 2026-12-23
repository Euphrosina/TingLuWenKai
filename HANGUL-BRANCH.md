# 韩文补全版 / Hangul branch notes

`v1.2.1` 在原两枚 TTF 之外，另添两枚：`TingLuWenKai-Hangul-Regular.ttf` 与 `TingLuWenKai-Hangul-Light.ttf`。原来的两枚一个字节没动，等宽那一支也没碰。

这一版把韩文轮廓整个换成了 **LXGW WenKai KR**（霞鹜文楷韩文版，Klee One 硬笔楷书一脉）自带的谚文。先前那套方头黑体的骨架不再用，端头圆化的做法也一并收起。

## 补了什么

| 区段 | 码位 |
| --- | --- |
| 预组合音节 U+AC00–D7A3 | 11,172 |
| 兼容 Jamo U+3130–318F | 94 |
| 合计新增 | 11,266 码位 / 11,266 副轮廓 |

两枚都由 29,093 码位 / 29,063 字形变成 **40,359 码位 / 40,329 字形**；新增字形一律 `uniXXXX` 命名，步进统一 1000，与汉字同占一格。

Regular 与 Light 各配 LXGW WenKai KR 的同名字重，韩文骨架跟着字重走，不再两枚共用一档。

## 为什么是这一路笔意

楷体汉字讲究起收与提按，方头黑体的韩文摆进来会像一支笔忽然换了另一支。LXGW WenKai KR 属 Klee One 硬笔楷书一脉，是同一套书写体系里长出来的谚文；字面留白、笔画气质与汀鹭文楷相称。把「한 鹭」并排看，端头与重心是一路的。

## 字面怎么对齐

两路源与基底**同为 UPM 1000、全角步进 1000**，所以轮廓一根线没缩放、没拉伸，只做平移：

| 区段 | 源字面中心 | 平移 | 对齐后中心 |
| --- | --- | --- | --- |
| 音节 | (480, 353) | (19, 26) | (499, 379) |
| 兼容 Jamo | (503, 345) | (-4, 34) | (499, 379) |

`(499, 379)` 是汀鹭文楷汉字平均字面中心（抽 3,000 字实测）。两档字重的源字面中心相同，故平移量也相同。轮廓采用深拷贝后整体平移，轮廓数、点序与 flags 全保留，连上游一处退化的单点轮廓也没丢。

实测几个字的 bbox（单位 1/1000 em）：

| 字 | bbox |
| --- | --- |
| 中 | (186, -79, 817, 826) |
| 文 | (105, 7, 948, 784) |
| 가 | (110, -75, 969, 842) |
| 한 | (107, -53, 936, 839) |
| 글 | (97, -54, 963, 761) |

## 实测验收

28 项逐项通过，台账写在 `specimens/验收台账.json`。

- 原有 29,063 枚字形的轮廓、步进与 hinting 指令逐项一致，差异 0
- 原有 29,093 个 cmap 指向零变化；`hhea`、`OS/2`、`GSUB`、`gasp` 逐字节一致，`head` 除校验和外逐字段一致
- `vert` / `vrt2` 的 31 组竖排标点替换、垂直度量 984 / -269、UPM 1000、`isFixedPitch` 相关字段全部沿用
- 11,266 个新增码位的步进只有 1000 一个值；韩文轮廓与源逐点比对差异 0（仅平移）；音节字面中心实测 (499.1, 379.4)
- 新增字形 bbox 未越出基底全局边界 (-55, -263, 1018, 884)
- 三张样张四边 9% 安全区逐像素核过，墨迹 0 越界；缺字 0

## 诚实的边界

- 上游谚文是硬笔等线手写体，笔画粗细比楷体汉字均匀；气质同路，但汉字的提按顿挫不会复制到谚文上
- 没有 Jamo 组合用的 GSUB 规则；靠预组合音节显示韩文，不靠输入法现场拼
- `vert` / `vrt2` 覆盖的是原有竖排标点，韩文竖排要手动排
- 扩展 B、Hangul 之外的其他文字仍未补；私用区那 80 个码位照旧
- 空轮廓 1 枚，是上游兼容 Jamo 的填充位，照单收下

## 复现

```bash
pip install fonttools pillow
python3 scripts/build_tinglu_hangul.py \
  --src ../_tinglu \
  --sources /path/to/LXGWWenKaiKR-sources \
  --out ../_tinglu_hangul/fonts
python3 scripts/render_tinglu_hangul_specimens.py
python3 ../verify_tinglu_hangul_121.py
```

脚本里的 `SHIFT_SYLLABLE` 与 `SHIFT_JAMO` 决定平移量，全程 `scale = 1.0`。样张自检与验收结果写在 `specimens/` 下。

---

**English.** `v1.2.1` replaces the Hangul outlines with those from LXGW WenKai KR, the Korean edition of the Klee One–derived hard-pen Kai family. Two fonts, `TingLuWenKai Hangul` Regular and Light, each paired with the matching source weight; the original TTFs and the monospace branch are untouched. 11,266 codepoints / outlines were added: 11,172 precomposed syllables U+AC00–D7A3 plus 94 compatibility Jamo, all at full-width advance 1000. Both sources and the base are UPM 1000, so no scaling is applied — syllables are shifted (19, 26) and Jamo (-4, 34) to land on the Chinese face centre (499, 379). Originally 29,093 codepoints / 29,063 glyphs; now 40,359 / 40,329. 28 checks pass; all original outlines, metrics, hinting and GSUB features are unchanged. The upstream Hangul is an even-stroke hard-pen hand, so the Kai-style pressure modulation of the Chinese is not reproduced in Korean. No Jamo composition GSUB is included.
