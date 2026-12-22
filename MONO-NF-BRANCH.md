# 汀鹭臻楷等宽 · Mono NF 分支说明

`v1.100` 从汀鹭文楷派生出**两枚家族、四枚字体**：`TingLuZhenKai Mono NF` / 汀鹭臻楷等宽（无连字）与 `TingLuZhenKai Mono NF Lig` / 汀鹭臻楷等宽 · 连字（162 组编程连字），各有 Regular 与 Light。原来的两枚 TTF 一个字节没动。

## 名字

中文名 **汀鹭臻楷等宽**，连字版作「汀鹭臻楷等宽 · 连字」；英文 `TingLuZhenKai Mono NF` 与 `TingLuZhenKai Mono NF Lig`。「汀鹭」仍是苏轼那句「鱼翻藻鉴，鹭点烟汀」里的白鹭与沙汀，「臻」是趋于、达到——从手写楷体到能进终端的成品，正好是臻的过程。

名字既已另起，`name` 表版权行（nameID 0 / 13）里的保留字名声明便不再跟着走；版权声明本身原样保留，商标字段移除，描述字段改写成这一版自己的说法。

## 做了什么

| 项目 | 数值 |
| --- | --- |
| 基底 | 汀鹭文楷 Regular / Light，TrueType glyf，UPM 1000 |
| 1 cell / 2 cell | 500 / 1000 |
| 汉字与西文比 | 严格 2:1 |
| 码位 / 字形 | 39,392 / 39,442（无连字）、39,604（带连字） |
| NF 私用区图标 | 10,379 枚（BMP 3,499 + 补充 PUA-A 6,880） |
| 编程连字 | 162 组，`calt` + `liga` |
| 竖排标点 | `vert` / `vrt2` 31 组，两版都保留 |
| 字重 | Regular 400 / Light 300，静态单字重 |

**等宽化。** 原字体的步进有 1000 与 203–999 两类。现在所有非组合字形归到 1 cell 500 或 2 cell 1000；轮廓**只在格内平移居中，不拉伸、不缩放、不改笔画**。528 枚（Regular）/ 526 枚（Light）字形做了平移，平移后字形指令换成空指令，避免 hinting 指向旧坐标。`post.isFixedPitch = 1`，Panose 比例值 9，垂直度量仍是 984 / -269，终端行高不变。

**NF 图标。** 取自一套以 OFL 1.1 发布的 Nerd Fonts 补丁字体（UPM 2000，图标格宽 1220）。逐码位把二次轮廓按 `500 / 1220` 等比缩放，每枚恰好一格；`cmap` 加 format 12 子表，高位图标才找得出来。原字体私用区本来有 80 个码位带字形，这 80 个在 NF 分支里改指向 NF 图标（原字形对象仍在，没有删除）。

**编程连字。** 复用另一仓库 `build_ligature.py` 的形状生成代码，按 500 格宽重画 162 组，三次曲线精确转成 TrueType 二次轮廓（`Cu2QuPen`，容差 1 单位），GSUB 用 lookup type 4 挂到 `calt` 与 `liga`。连字宽度是 `n × 500`，关掉特性后逐字排开，总宽不变。

## 实测验收

- 四枚字体均可被 fontTools 与 Pillow（RAQM）正常打开、渲染
- 步进只留 `0 / 500 / 1000`；连字字形宽度另计（`n × 500`），不在 cmap 里
- 原 29,093 个码位保留 29,013 个同名映射，差额 80 个正是被 NF 图标接管的私用区
- 抽样 3,000 枚原字形轮廓核对：与对应基底逐点比对，仅存在常量 x 平移，无变形
- 抽样 300 枚 NF 图标：空轮廓 0
- GSUB：无连字版 `vert` / `vrt2`；连字版 `calt` / `liga` / `vert` / `vrt2`，162 条连字规则 + 31 条竖排替换
- `cmap`：format 4 (3,1)/(0,3) 各 32,512，format 12 (3,10)/(0,4) 各 39,392，原 UVS format 14 表保留
- RAQM 实测 `=> !==` 等 24 组连字开关：形状由 GSUB 变化，`getlength` 总宽不变
- 三张样张四边 9% 安全区逐像素核过，墨迹越界 0；缺字 0；最长逻辑高 1250，不超三屏
- 四枚字体的中文家族名为汀鹭臻楷等宽（连字版加「· 连字」），版权行已去掉保留字名声明

## 构建与复现

```bash
pip install fonttools pillow

python3 build/build_mono_nf.py \
  --src /path/to/TingLuWenKai \
  --nf /path/to/NerdFonts-Patched-OFL.ttf \
  --out fonts
python3 build/preview_mono_nf.py
```

`build_mono_nf.py` 另需一份含完整 Nerd Fonts 私用区、以 OFL 1.1 发布的补丁字体作为图标来源，并借用 `build_ligature.py` 的连字形状代码；`preview_mono_nf.py` 需要 Pillow 的 RAQM 排版引擎。样张自检结果写在 `images/样张自检.json`。

## 诚实的边界

- 等宽化只平移不缩放，个别原本较宽的拉丁字形墨迹会略越出 1 cell；列对齐由 advance 保证，不受影响。
- NF 图标沿用上游轮廓，没有跟着中文一起做圆润化，端头比手写楷体利落。
- 平移过的字形清掉了 hinting 指令，屏显小字交给系统自动 hinting。
- 上游补丁字体只提供私用区图标，不提供汉字；汉字覆盖仍是原字体的约 2.9 万码位，没有扩展 B 与 Hangul。
- 80 个原私用区码位在 NF 分支显示的是 NF 图标，不再是原字形；想看原来的符号请用汀鹭文楷。

来源、版权行与许可台账见 [MONO-NF-NOTICES.md](MONO-NF-NOTICES.md)。

---

**English summary.** `TingLuZhenKai Mono NF` (汀鹭臻楷等宽) is the monospace programming member of the family: 1 cell 500 / 2 cell 1000, 10,379 Nerd Fonts PUA icons, 162 `calt`/`liga` ligatures in the Lig family, and the original `vert`/`vrt2` substitutions preserved. Base outlines are translated but never scaled. The Reserved Font Name statement no longer follows this branch, so the TingLuZhenKai name is used here.
