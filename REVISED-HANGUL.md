# 修复韩文版 / Revised Hangul notes

`v1.3.0` 在修复版之外，另添 `TingLuWenKai-Revised-Hangul-Regular.ttf` 与 `TingLuWenKai-Revised-Hangul-Light.ttf`，家族 `TingLuWenKai Revised Hangul`（中文「汀鹭文楷 · 修复韩文版」）。

## 补了什么

| 区段 | 码位 |
| --- | --- |
| 预组合音节 U+AC00–D7A3 | 11,172 |
| 兼容 Jamo U+3130–318F | 94 |
| 合计新增 | 11,266 码位 / 11,266 副轮廓 |

两枚都由 29,063 码位 / 29,064 字形变成 **40,329 码位 / 40,330 字形**；新增字形一律 `uniXXXX` 命名，步进统一 **955**，与修复版汉字同占一格。

谚文轮廓来自 **LXGW WenKai KR**（Klee One 硬笔楷书一脉）v0.902，Regular 配 Regular、Light 配 Light，两档字重各有各的骨架。

## 姿态怎么对齐

韩文不是直接搬进来，而是施加与修复版**完全同款**的姿态变换：中宫收紧 `MIDK=0.09`、横画上斜 `SLOPE=0.038`、轻微右倾 `SHEAR=0.018`、字面收窄 `SX=0.955` / `SY=1.020`、控制点确定性微弧 `ORGANIC=3.0`；哈希种子用码位，可复现。

再按字面中心平移：音节 (17, 22)、兼容 Jamo (-5, 33)，两者都落到修复版汉字平均字面中心 **(498, 379)**。实测音节字面中心 (498.0, 379.4)，两档字重一致。轮廓采用深拷贝后逐点变换，轮廓数、点序与 flags 全保留，新字形的 hinting 指令清空。

## 实测验收

**38 项逐项通过**，台账在 `specimens/验收台账.json`。

- 原有 29,064 枚字形的轮廓与步进逐点一致，原 29,063 个 cmap 指向零变化
- `hhea`、`GSUB`、`GPOS`、`STAT`、`DSIG`、`gasp`、`VORG` 逐字节一致；OS/2 仅覆盖位与平均宽度随新增区段重算，panose 逐字段一致
- 11,266 个新增码位步进只有 955 一个值；韩文轮廓与源变换后逐点比对差异 0
- 音节字面中心 (498.0, 379.4)；新增字形 bbox 未越出全局边界 (-43, -292, 994, 906)
- GDEF 类定义与竖排 `vmtx` 都补进新字形；`vert` / `vrt2` 与 1,197 组 kern 照旧
- 两张对比图四边 9% 安全区墨迹 0 越界、缺字 0

## 来源与许可

整份字体软件按 **SIL Open Font License 1.1** 发布，许可全文与版权头见 [`OFL-REVISED.txt`](./OFL-REVISED.txt)。

| 项目 | 内容 |
| --- | --- |
| 基底 | 修复版汀鹭文楷，两枚静态 TTF，Copyright 2026 TingLuWenKai Project |
| 韩文来源 | LXGW WenKai KR v0.902，`fonts/TTF/LXGWWenKaiKR-Regular.ttf` 与 `LXGWWenKaiKR-Light.ttf` |
| 上游版权行 | Copyright 2025-2026 LXGW；Copyright 2020 The Klee Project Authors |
| 许可 | SIL OFL 1.1；上游保留字名「霞鹜」「LXGW」不用于衍生字体名 |
| 本次改动 | 同款姿态变换 + 字面中心平移，不重绘；清掉新字形的源 hinting 指令 |

上游版权行写进两枚新字体 `name` 表 copyright 与 `OFL-REVISED.txt` 首部；许可全文随包附带。分发时附许可全文，不得单独出售字体本身；样张图片属于「用字体创建的文档」，不受字体许可约束。

## 诚实的边界

- 上游谚文是硬笔等线手写体，笔画粗细比楷体汉字均匀；气质同路，但汉字的提按顿挫不会复制到谚文上
- 没有 Jamo 组合用的 GSUB 规则，靠预组合音节显示韩文
- `vert` / `vrt2` 覆盖的是原有竖排标点，韩文竖排要手动排
- 兼容 Jamo 只有 94 枚，是上游所给的全部；扩展 Jamo 区段不在此版覆盖内
- 空轮廓 1 枚，是上游兼容 Jamo 的填充位，照单收下

## 复现

```bash
pip install fonttools pillow
python3 scripts/build_revised_hangul.py \
  --base /path/to/revised-fonts \
  --sources /path/to/LXGWWenKaiKR-sources \
  --out /path/to/out
python3 scripts/render_revised_compare.py
python3 scripts/verify_revised_hangul.py
```

脚本里的 `SHIFT_SYLLABLE` 与 `SHIFT_JAMO` 决定平移量，姿态参数与修复版一致。

---

**English.** `v1.3.0` adds `TingLuWenKai Revised Hangul` Regular and Light, built on the revised edition. 11,266 codepoints / outlines were added (11,172 precomposed syllables U+AC00–D7A3 plus 94 compatibility Jamo), all at advance 955. The Hangul outlines come from LXGW WenKai KR v0.902 and receive exactly the same geometric transform as the revised Chinese, then are shifted (17, 22) for syllables and (-5, 33) for Jamo to land on the Chinese face centre (498, 379). Originally 29,063 codepoints / 29,064 glyphs; now 40,329 / 40,330. 38 checks pass; all original outlines, widths, metrics and OpenType features are unchanged. The upstream Hangul is an even-stroke hard-pen hand, so the Kai-style pressure modulation of the Chinese is not reproduced in Korean.
