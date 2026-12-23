# 来源与许可台账 / Source and license notes

整份字体软件按 **SIL Open Font License 1.1** 发布，许可全文与版权头见 [`OFL-HANGUL.txt`](./OFL-HANGUL.txt)。

## 1. 字形骨架

| 项目 | 内容 |
| --- | --- |
| 基底 | 汀鹭文楷 TingLuWenKai，两枚静态 TTF，Copyright (c) 2026 穗穗念 |
| 许可 | SIL OFL 1.1 |
| 本次改动 | 只新增韩文区段的字形与 cmap 条目；原有 29,063 枚字形、hinting、GSUB 与度量一概未动 |

基底的版权声明写进两枚新字体的 `name` 表 copyright（nameID 0）；家族、完整名、PostScript 名与版本字段改写为韩文补全版自己的说法。

## 2. 韩文轮廓

| 项目 | 内容 |
| --- | --- |
| 来源 | LXGW WenKai KR（霞鹜文楷韩文版）v0.902，`fonts/TTF/LXGWWenKaiKR-Regular.ttf` 与 `LXGWWenKaiKR-Light.ttf` |
| 字形谱系 | 基于 Fontworks Klee One 衍生，Copyright 2025-2026 LXGW；Copyright 2020 The Klee Project Authors |
| 许可 | SIL OFL 1.1，保留字名「霞鹜」「LXGW」不用于衍生字体名 |
| 数量 | 11,266 个码位、11,266 副轮廓；预组合音节 11,172，兼容 Jamo 94 |
| 本次改动 | 不缩放、不重绘，只按字面中心平移（音节 (19, 26)，兼容 Jamo (-4, 34)），步进统一 1000；清掉源 hinting 指令 |

上游版权行写进两枚新字体 `name` 表 copyright 与 `OFL-HANGUL.txt` 首部；许可全文随包附带。

## 3. OFL 1.1 合规要点

- 字体软件整体以 OFL 1.1 发布，不夹带其他许可的字体文件
- 分发时附 `OFL-HANGUL.txt` 全文与上游版权行
- 不得单独出售字体本身；样张图片属于「用字体创建的文档」，不受字体许可约束
- 衍生字体名不使用上游保留字名；`TingLuWenKai Hangul` 为独立家族名
- `name` 表保留 license 描述与许可 URL 字段，指向 OFL

## 4. 考据数字

构建与验收的全部数字（40,359 码位、40,329 字形、11,266 个韩文码位、平移量、9% 安全区、28 项验收）均可在 [`HANGUL-BRANCH.md`](./HANGUL-BRANCH.md)、`specimens/样张自检.json`、`specimens/验收台账.json` 与 `scripts/build_tinglu_hangul.py` 里查回。
