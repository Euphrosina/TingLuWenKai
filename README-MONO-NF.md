# 汀鹭臻楷等宽 · TingLuZhenKai Mono NF

[![version 1.100](https://img.shields.io/badge/version-1.100-52344a?style=flat-square)](MONO-NF-BRANCH.md) [![SIL OFL 1.1](https://img.shields.io/badge/license-SIL%20OFL%201.1-52344a?style=flat-square)](OFL.txt) [![1:2 monospace](https://img.shields.io/badge/pitch-1%3A2-2f6f4f?style=flat-square)](MONO-NF-BRANCH.md) [![NF icons 10,379](https://img.shields.io/badge/NF%20icons-10%2C379-2f6f4f?style=flat-square)](MONO-NF-NOTICES.md) [![ligatures 162](https://img.shields.io/badge/ligatures-162-2f6f4f?style=flat-square)](MONO-NF-BRANCH.md)

一支楷体住进终端：中文两格，图标一格，`=>` 牵成箭也不多迈半步。
A Kai-style Chinese typeface turned monospace programming font: 2:1 pitch, an icon in every cell, and arrows that keep their width.

![代码编辑器风样张](images/specimen-editor.png)

## 两枚家族 Four files

| 家族 Family | 文件 Files | 说明 |
| --- | --- | --- |
| **TingLuZhenKai Mono NF**（汀鹭臻楷等宽） | `TingLuZhenKai-Mono-NF-Regular.ttf`, `TingLuZhenKai-Mono-NF-Light.ttf` | 等宽 + 完整 NF 图标，老老实实逐字排开 |
| **TingLuZhenKai Mono NF Lig**（汀鹭臻楷等宽 · 连字） | `TingLuZhenKai-Mono-NF-Lig-Regular.ttf`, `TingLuZhenKai-Mono-NF-Lig-Light.ttf` | 再加 162 组编程连字 |

## 特点 Features

- **严格等宽**：1 cell 500 / 2 cell 1000，汉字两格、西文与图标一格，`isFixedPitch = 1`，终端行高不变
- **图标齐全**：10,379 个私用区码位，含 6,880 枚补充 PUA-A 高位图标（靠 cmap format 12 装入）
- **会写连字**：162 组 `calt` / `liga`，`=>`、`!==`、`<->` 由字体自己成形，总宽一格不变
- **竖排仍在**：`vert` / `vrt2` 31 组标点替换两版都保留
- **原笔画未改**：等宽化只把字形在格内平移居中，不拉伸、不缩放、不改笔形
- **两档字重**：Regular 400 与 Light 300，静态单字重

![ilL10Oo 与格线尺](images/specimen-ilL10Oo.png)

![162 组连字开关对照](images/specimen-ligatures.png)

## 名字的来历 Naming

「汀鹭」还是苏轼那句「鱼翻藻鉴，鹭点烟汀」里的白鹭与沙汀；「臻」是趋于、达到——从一枚手写楷体，到补齐图标、等宽化、连字能进终端的成品，正好是臻的过程。中文名 **汀鹭臻楷等宽**，英文顺着 `TingLuZhenKai Mono NF`，连字版加 `Lig`。

名字既已另起，版权行里那句保留字名声明便不再跟着走；版权声明本身原样留着。

## 装进终端 Install

把 `.ttf` 双击安装，编辑器里写：

```json
"editor.fontFamily": "'TingLuZhenKai Mono NF Lig', monospace",
"editor.fontLigatures": true
```

想关连字就把字体名换成 `'TingLuZhenKai Mono NF'`，或把 `fontLigatures` 设为 `false`。

## 自己构建 Build

```bash
pip install fonttools pillow
python3 build/build_mono_nf.py --src /path/to/TingLuWenKai --nf /path/to/NerdFonts-Patched-OFL.ttf --out fonts
python3 build/preview_mono_nf.py
```

## 已知限制 Notes

- 等宽化只平移不缩放，个别原本较宽的拉丁字形墨迹会略越出一格；列对齐由 advance 保证
- NF 图标沿用上游轮廓，没有跟着中文做圆润化，端头比手写楷体利落
- 平移过的字形清掉了 hinting 指令，屏显小字交给系统自动 hinting
- 图标源只提供图标，不提供汉字；没有扩展 B，也没有 Hangul
- 汀鹭文楷私用区那 80 个码位在这一支显示 NF 图标，想看原来的符号请用汀鹭文楷

技术细节见 [MONO-NF-BRANCH.md](MONO-NF-BRANCH.md)，来源与许可台账见 [MONO-NF-NOTICES.md](MONO-NF-NOTICES.md)。

---

**English.** `TingLuZhenKai Mono NF` (汀鹭臻楷等宽) is the monospace programming member of the family: 1 cell 500 / 2 cell 1000 pitch, 10,379 Nerd Fonts PUA icons, 162 `calt`/`liga` ligatures (Lig family) and the original `vert`/`vrt2` substitutions.
