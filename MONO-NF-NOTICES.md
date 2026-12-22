# 来源与许可台账 / Source and license notices

本文件记录 `TingLuZhenKai Mono NF` 与 `TingLuZhenKai Mono NF Lig` 的全部上游来源、改动与许可处理。整份字体软件按 **SIL Open Font License 1.1** 发布，许可全文见 [OFL.txt](OFL.txt)。

## 1. 字形骨架

| 项目 | 内容 |
| --- | --- |
| 上游 | 汀鹭文楷 TingLuWenKai，Copyright (c) 2026 穗穗念 (QQ: 3633190269) |
| 许可 | SIL OFL 1.1 |
| 保留字名声明 | 不再随这一支沿用 |
| 本次改动 | 步进归到 1 cell 500 / 2 cell 1000，轮廓仅在格内平移居中；`isFixedPitch = 1`；Panose 比例值 9；平移字形换空 hinting 指令 |

版权声明保留在 `OFL.txt` 首行，并写进四枚字体的 `name` 表 copyright（nameID 0）与 license description（nameID 13）字段；其中保留字名声明不再随这一支沿用。商标字段（nameID 7）移除，描述字段（nameID 10）写成这一版自己的说法。

**关于名字。** 名字既已另起，这一支用回汀鹭一脉：中文 **汀鹭臻楷等宽**（连字版加「· 连字」），英文 `TingLuZhenKai Mono NF` / `TingLuZhenKai Mono NF Lig`。字体内部 Family Name、Full Name、PostScript Name 与中文名一并写齐；版权声明本身原样保留。

## 2. 私用区图标

| 项目 | 内容 |
| --- | --- |
| 直接来源 | 一套以 SIL OFL 1.1 发布的 Nerd Fonts 补丁字体（TrueType glyf，UPM 2000，图标格宽 1220） |
| 图标谱系 | [Nerd Fonts](https://github.com/ryanoasis/nerd-fonts) 的 Powerline、Powerline Extra、Font Awesome、Octicons、Devicons、Codicons、Seti-UI、Weather、Material Design Icons 等图标集；各图标集自有许可，由上游补丁字体统一以 OFL 1.1 集成 |
| 数量 | 10,379 个私用区码位：BMP `U+E000–F8FF` 3,499 枚，补充 PUA-A `U+F0000+` 6,880 枚 |
| 本次改动 | 逐码位按 `500 / 1220` 等比缩放为 1 cell，未重绘、未增删、未改码位；`cmap` 加 format 12 子表 |

上游字体原有 80 个私用区码位带字形（`U+E815` 一带），在 NF 分支改指向 NF 图标；原字形对象仍保留在字体里，没有删除，想看原来的符号请用汀鹭文楷。Nerd Fonts 各图标集的原始版权与许可归各自权利人所有，随上游补丁字体的 OFL 分发；追溯单个图标集许可请查 Nerd Fonts 项目内的 `LICENSE` 与各图标集说明。

## 3. 连字与竖排

162 组编程连字由另一仓库 `build_ligature.py` 的形状代码生成，按 500 格宽重新实例化并转成 TrueType 二次轮廓，属于本项目自有形状，不引入新的第三方字形。31 组 `vert` / `vrt2` 竖排标点替换从原字体读出映射后，在连字版用 feaLib 一并写回，两版都保留。

## 4. OFL 1.1 合规要点

- 字体软件整体以 OFL 1.1 发布，不夹带其他许可的字体文件
- 分发时附 `OFL.txt` 全文与上游版权行
- 保留字名声明不再沿用，版权声明本身原样保留
- 不得单独出售字体本身；样张图片属于「用字体创建的文档」，不受字体许可约束
- `name` 表保留 licenseDescription 与 licenseInfoURL 字段

## 5. 考据数字

39,392 码位、39,442 / 39,604 字形、10,379 枚图标、162 组连字、31 组竖排替换、528 / 526 枚平移、9% 安全区等，均可在 [MONO-NF-BRANCH.md](MONO-NF-BRANCH.md)、`images/样张自检.json` 与 `build/build_mono_nf.py` 里查回，不依赖外部未公开资料。
