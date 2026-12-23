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
| 字形谱系 | Noto Sans CJK / Source Han Sans 一系的 Hangul 音节、Jamo 与兼容字母，Copyright 2014–2022 Adobe，SIL OFL 1.1 |
| 集成形态 | 一套以 OFL 1.1 发布的等宽补丁字体（UPM 2000、全角格 2440），由上游项目统一集成 |
| 圆头处理 | 在该补丁字体的 `glyf` 二次轮廓上做几何圆化：平切端面换半圆帽、近直角磨圆；字腔、部件位置与笔画骨架照源保留 |
| 数量 | 11,623 个码位、11,622 副轮廓；预组合音节 11,172，Jamo 与扩展 451 |
| 本次改动 | 逐码位等比缩放 0.47、平移 (-76, 15)，在 1000 全角格内居中；步进统一 1000，未重绘、未增删笔画 |

各图标集与字形集的原始版权归各自权利人所有，随上游 OFL 字体分发；许可全文与 Adobe 版权行见 `OFL-HANGUL.txt` 首部。

## 3. OFL 1.1 合规要点

- 字体软件整体以 OFL 1.1 发布，不夹带其他许可的字体文件
- 分发时附 `OFL-HANGUL.txt` 全文与上游版权行
- 不得单独出售字体本身；样张图片属于「用字体创建的文档」，不受字体许可约束
- `name` 表保留 license 描述与许可 URL 字段，指向 OFL

## 4. 考据数字

构建与验收的全部数字（40,716 码位、40,685 字形、11,623 个韩文码位、0.47 倍率、9% 安全区等）均可在 [`HANGUL-BRANCH.md`](./HANGUL-BRANCH.md)、`specimens/样张自检.json` 与 `scripts/build_tinglu_hangul.py` 里查回。
