# 汀鹭文楷 · TingLuWenKai

[![version 1.000](https://img.shields.io/badge/version-1.000-2f6f4f?style=flat-square)](./README.md#技术规格) [![SIL OFL 1.1](https://img.shields.io/badge/license-SIL%20OFL%201.1-8f7a66?style=flat-square)](./OFL.txt) [![29,063 glyphs](https://img.shields.io/badge/glyphs-29%2C063-3b6ea5?style=flat-square)](./README.md#它认识多少字) [![29,093 codepoints](https://img.shields.io/badge/codepoints-29%2C093-3b6ea5?style=flat-square)](./README.md#它认识多少字) [![Hangul 11,266](https://img.shields.io/badge/Hangul-11%2C266-2f6f4f?style=flat-square)](./HANGUL-BRANCH.md) [![revised 2.000](https://img.shields.io/badge/revised-2.000-2f6f4f?style=flat-square)](./REVISED.md) [![40,329 codepoints](https://img.shields.io/badge/Hangul%20ed.-40%2C329-3b6ea5?style=flat-square)](./REVISED-HANGUL.md) [![2 static weights](https://img.shields.io/badge/weights-2-8f7a66?style=flat-square)](./README.md#两枚字体的分工) [![UPM 1000](https://img.shields.io/badge/UPM-1000-6b6b6b?style=flat-square)](./README.md#技术规格) [![GitHub stars](https://img.shields.io/github/stars/Euphrosina/TingLuWenKai?style=flat-square)](https://github.com/Euphrosina/TingLuWenKai/stargazers)

![题词头图：宣纸底，左侧「汀鹭文楷」与「鱼翻藻鉴，鹭点烟汀」，右侧竖排八字题词，朱砂落款印](./assets/汀鹭文楷-题词头图.png)


一句话说完：一支虚拟的笔，写下一枚手写楷体；名字借自苏轼「鱼翻藻鉴，鹭点烟汀」，水清如镜，鹭点烟汀，字也该这么轻。

English version · [中文版](./README.md)

![书卷竖排风样张：宣纸底上竖排苏轼《行香子·过七里濑》全词，含字符集总览、字号阶梯、反白块与「汀」「鹭」细节特写](./specimens/汀鹭文楷-书卷竖排风样张.png)

## 这里住着谁

按 GitHub 官方文档的说法，一篇 README 该先讲清楚「项目做什么、为什么有用、怎么开始、去哪求助、谁在维护」。那就照着这个顺序，慢慢说。

**它做什么。** 这是一份原样分发的中文楷体字库，两枚静态字重，作者是穗穗念。字体内部家族名 `TingLuWenKai`，版本 1.000，采用 SIL Open Font License 1.1。本仓库只把字体、许可全文、字段说明、样张与作者提供的赞助图收在一处，方便取用；**没有改动任何字形轮廓或字体元数据**。

**为什么有用。** 写字的人总想要一点手写的温度，又不愿字在屏幕小字号下糊成一团。它把统一汉字、扩展 A、假名、注音、拉丁与标点收在同一套度量里，UPM 1000，全角步进 1000，竖排标点还带了 `vert` 与 `vrt2` 两张替换表。于是横排能排，竖着读也站得住。

**给谁用。** 排诗词、做书卷风的版式、写中文界面稿，或者只是想让文档里那行小字不那么冷的人。它是一份字体文件，不是 npm 包，也不需要构建。

## 先看一眼长相

三张纸都是按[样张规范](./specimens/样张说明.md)铺的，主图取**书卷竖排风**：宣纸底、墨色、朱砂小印，极轻的颗粒轻到缩略图里看不见。

| 图 | 看什么 |
| :--- | :--- |
| [书卷竖排风主样张](./specimens/汀鹭文楷-书卷竖排风样张.png) | 五区块齐全，苏轼全词竖排，10 到 72 的字号阶梯与真实轮廓特写 |
| [竖版 4:5 预览](./specimens/汀鹭文楷-竖版预览.png) | 社交分享用，两档字重各排一行「一蓑烟雨任平生」 |
| [反向检验图](./specimens/汀鹭文楷-反向检验.png) | 深底浅字，专看 10 与 12 两档反白 |
| [汀鹭诗句集](./specimens/汀鹭文楷-诗句集.png) | 五条汀鹭诗句竖排成一页，出处与气质逐条标注 |

图里的每一个字都是这枚字体自己写的，没有混第二副字来撑场面。三张图四边 9% 安全区逐像素数过，墨迹全为 0；字符集总览只列字体真有的字，缺字跳过 0 个。

## 题词 · 汀洲白鹭

> **鱼翻藻鉴，鹭点烟汀。**
>
> —— 苏轼《行香子·过七里濑》

汀鹭文楷的名字几乎就是从这一句里长出来的：水清如镜，游鱼跃出；沙洲之上，白鹭点点。画面干净、留白足，正好对应楷体舒展清爽的气质。只有八个字，做仓库标语、字体预览页标题都刚刚好。

写进 README 抬头时，题词配一句释义，气质就立住了：

```text
汀鹭文楷

鱼翻藻鉴，鹭点烟汀。

取意汀洲白鹭，笔画舒展，气质温润。
```

![汀鹭诗句集：五条汀鹭诗句以汀鹭文楷竖排，右边起依次为苏轼、张可久、吴文英、李珣、顾况，左下横排出处与气质说明](./specimens/汀鹭文楷-诗句集.png)

### 其他可选的

| 诗句 | 出处 | 气质与用场 |
| :--- | :--- | :--- |
| 黄鹤矶头，白鹭汀洲，烟水共悠悠。 | 张可久《寨儿令》 | 更悠远，有江天辽阔感，适合做长一点的简介引子 |
| 数树梨花，晚风吹堕半汀鹭。 | 吴文英《齐天乐》 | 梨花如白鹭落满沙汀，比喻极巧，画面最唯美，适合做文创与竖排预览 |
| 下长汀，临深渡，惊起一行沙鹭。 | 李珣《渔歌子》 | 有动势，一行白鹭惊起，适合做动态演示配文 |
| 靃靡汀草碧，淋森鹭毛白。 | 顾况《白鹭汀》 | 全诗就叫《白鹭汀》，汀与鹭一句对足，青草配白羽，色彩感最强；缺点是字有点生僻（靃靡、淋森） |

五条里的每一个字，连同《行香子·过七里濑》全词，都在这枚字体的 29,093 个码位之内，没有替代稿，也没有借第二副字来凑。诗句集的竖排标点走的是字体自带 `vert` 映射后的字形，不是把横排逗号硬转过去。

## 把它抱回家

不需要装任何东西，只要把文件拿到手。

```bash
git clone https://github.com/Euphrosina/TingLuWenKai.git
cd TingLuWenKai
ls -lh fonts/
```

预期看到两枚 `.ttf`，加起来约 52 MB；另两枚是韩文补全版，见下一节：

```text
fonts/TingLuWenKai-Regular.ttf   26M
fonts/TingLuWenKai-Light.ttf     26M
```

然后按系统安装：

macOS：双击 `.ttf`，在「字体册」里点「安装字体」；或者放进 `~/Library/Fonts/`。

Windows：右键 `.ttf`，选「为所有用户安装」；或者拖进 `C:\Windows\Fonts`。

Linux：放进 `~/.local/share/fonts/`，再跑一次 `fc-cache -fv`。

装完如果软件还显示旧字形，把那个软件关掉重开一次就好，字体缓存偶尔需要被轻轻拍一下。

> [!NOTE]
> 两枚都是普通 TrueType，单文件约 26 MB，远低于 GitHub 单个文件 100 MB 的限制，因此没有用 Git LFS。仓库里的 `.gitattributes` 只是把字体与图片标成二进制，免得 Git 好心地把它们当文本去比对。

## 韩文补全版 Hangul

另有两枚 `TingLuWenKai-Hangul-Regular.ttf` 与 `TingLuWenKai-Hangul-Light.ttf`。汉字与 한글 同坐一列，硬笔楷书，同一支笔：11,172 枚预组合音节 U+AC00–D7A3，加上 94 枚兼容 Jamo 共 11,266 个韩文码位，步进统一 1000，与汉字同占一格。

谚文轮廓来自 LXGW WenKai KR（Klee One 硬笔楷书一脉），Regular 与 Light 各配同名字重。两路源与基底同为 UPM 1000、全角步进 1000，一根线没缩放，只按字面中心轻轻平移。原来的两枚一个字节没动，装哪枚随你。

![韩文补全版主样张](./specimens/specimen-hangul-main.png)

![谚文与音节](./specimens/specimen-hangul-jamo.png)

![改前改后](./specimens/specimen-hangul-compare.png)

上游谚文是硬笔等线手写体，笔画粗细比楷体汉字均匀，气质同路但汉字的提按顿挫不会复制到谚文上；没有 Jamo 组合用的 GSUB 规则，靠预组合音节显示韩文。扩展 B 与 Hangul 之外的文字仍未补。完整说明在 [README-HANGUL.md](./README-HANGUL.md)，技术细节与验收数字在 [HANGUL-BRANCH.md](./HANGUL-BRANCH.md)，来源与许可台账在 [HANGUL-NOTICES.md](./HANGUL-NOTICES.md)。

## 修复版与修复韩文版

另有两枚修复版 `TingLuWenKai-Revised-Regular.ttf` / `TingLuWenKai-Revised-Light.ttf`（各附 WOFF2），内部版本 2.000。补齐了元数据、字重、cmap 通道、竖排度量与 GPOS 字偶距，剥离失效的 hinting 指令；姿态上中宫收紧、横画上斜、轻微右倾、字面收窄，全角步进由 1000 变成 955。原两枚仍然照旧。

![前后 · 姿态与字面](./specimens/specimen-revised-compare.png)

在此之上，两枚 `TingLuWenKai-Revised-Hangul-Regular.ttf` / `TingLuWenKai-Revised-Hangul-Light.ttf` 补入 11,266 个韩文码位（11,172 枚预组合音节 + 94 枚兼容 Jamo），谚文取自 LXGW WenKai KR，施加与修复版同款姿态变换，字面中心同落 (498, 379)，步进统一 955。两枚都由 29,063 码位变成 40,329 码位，38 项验收全通过。

![前后 · 한글 进门](./specimens/specimen-hangul-before-after.png)

完整说明见 [修复版说明](./REVISED.md) 与 [修复韩文版说明](./REVISED-HANGUL.md)，来源与许可台账随 [`OFL-REVISED.txt`](./OFL-REVISED.txt) 附带。

## 第一次使用

最小的一步，先在网页里试：

```html
<p style="font-family: 'TingLuWenKai', serif; font-size: 20px;">
  鱼翻藻鉴，鹭点烟汀。但远山长，云山乱，晓山青。
</p>
```

想竖着读，可用 `writing-mode: vertical-rl`；字体自带的 `vert` 会把逗号、句号、顿号与引号换成竖排形式，不用拿横排标点硬转。

在 CSS 里正式声明时，两档字重都写上：

```css
@font-face {
  font-family: "TingLuWenKai";
  src: url("./fonts/TingLuWenKai-Light.ttf") format("truetype");
  font-weight: 300;
  font-style: normal;
  font-display: swap;
}

@font-face {
  font-family: "TingLuWenKai";
  src: url("./fonts/TingLuWenKai-Regular.ttf") format("truetype");
  font-weight: 400;
  font-style: normal;
  font-display: swap;
}
```

有一点要老实说：两枚文件的 `OS/2` 里 `usWeightClass` 都写着 400，字重名分别是 Light 与 Regular。写 `bold` 时浏览器会自己合成粗体，那是浏览器的主意，不是字体里真藏了另一套骨架。

## 两枚字体的分工

| 文件 | 字重名 | 适合谁 |
| :--- | :--- | :--- |
| `fonts/TingLuWenKai-Regular.ttf` | Regular | 正文、标题、屏幕小字 |
| `fonts/TingLuWenKai-Light.ttf` | Light | 想再轻一点的诗词与竖排 |

两枚的字符覆盖完全一致，都是 29,093 个码位、29,063 个字形；差别只在笔画的轻重。

## 技术规格

| 项目 | 数值 |
| :--- | :--- |
| 字体格式 | TrueType，静态单字重 |
| 家族名 / PostScript 名 | `TingLuWenKai` / `TingLuWenKai-Regular`、`TingLuWenKai-Light` |
| 版本 | 1.000 |
| unitsPerEm | 1000 |
| 字形总数 | 29,063 |
| 字符映射数 | 29,093 |
| 全角步进 | 1000 |
| 垂直度量 | ascent 984 / descent -269 |
| GSUB 特性 | `vert`、`vrt2`（共 31 组竖排标点替换） |
| 嵌入限制 | `fsType = 0`，不设限制 |
| 许可 | SIL OFL 1.1，含保留字名声明 |

`unitsPerEm` 可以理解成「一个 em 被切成多少格」。这里切成 1000 格，汉字与全角符号正好占满一格，横排竖排都不必额外调字号。

## 它认识多少字

| 范围 | 收录数 |
| :--- | ---: |
| CJK 统一汉字 U+4E00–U+9FFF | 20,902 |
| 扩展 A 区 U+3400–U+4DBF | 6,530 |
| 基本拉丁 U+0020–U+007E | 95 |
| 平假名 U+3040–U+309F | 83 |
| 片假名 U+30A0–U+30FF | 86 |
| 注音 U+3100–U+312F | 37 |
| CJK 标点 U+3000–U+303F | 24 |
| 全角与半角形式 U+FF00–U+FFEF | 108 |
| 兼容汉字 U+F900–U+FAFF | 21 |

**没有扩展 B，也没有 Hangul 音节**，遇到极生僻的人名地名会掉豆腐块，这不是合并出了错，是原材料里就没有。私用区另有 80 个码位，样张没有拿它们充数。

## 请作者喝一杯咖啡

作者穗穗念提供的微信支付赞助图放在这里，喜欢这枚字的话，可以顺手请一杯：

![微信支付赞助图：绿色底，上书「推荐使用微信支付」，中间是收款二维码，落款「穗穗念」](./assets/sponsor-wechat.png)

二维码是作者给的收款码（`wxp://` 面对面收付款链接），本仓库原样转载，没有改动、没有重绘、没有加边框。扫码前看清收款方是「穗穗念」就好。

> [!NOTE]
> 赞助全凭心意，与许可无关。字体按 SIL OFL 1.1 免费使用、修改与再分发，赞助不会换来任何额外授权，也不会改变许可条款。

## 有几件小事想先说清楚

**保留字名。** 版权行里写着 `with Reserved Font Name '汀鹭文楷', 'TingLuWenKai'`。原样分发没问题；若你修改后再分发，按 OFL 就不能再叫这两个名字了。

**上游来源要留意。** 作者自己的[字段说明](./字段说明.txt)里提醒过：若这枚字库是在第三方 OFL 字库（霞鹜文楷、Noto / 思源、更纱黑体等）基础上增修而来，再分发时还得保留上游版权行并遵守上游的保留字名。本仓库只做原样收录与样张渲染，没有替任何一路擅自点头。

**字段与字形都没动。** 作者给的两枚 TTF 里已写好版权、商标、设计者、名称出处、许可描述与 `fsType = 0`；字段说明里附了 MD5 与字段自查结果。本仓库上传前后哈希一致，可用 `SHA256SUMS.txt` 复核。

**竖排是手动排的。** 样张规范里的脚本只实现常规单栏，书卷竖排风与竖排栏按规范手动排版，逐项自检写在 `specimens/样张自检.json`。

## 仓库里都有什么

全部用相对链接写成，clone 下来也能点得动。

- [`fonts/`](./fonts/) —— 两枚原始 TTF，一字未改
- [`OFL.txt`](./OFL.txt) —— SIL OFL 1.1 全文与版权头
- [`字段说明.txt`](./字段说明.txt) —— 作者写的元数据与自查记录
- [`specimens/`](./specimens/) —— 三张古风样张、说明、自检台账与可复现脚本
- [`assets/汀鹭文楷-题词头图.png`](./assets/汀鹭文楷-题词头图.png) —— 2:1 题词头图，首页第一屏
- [`specimens/汀鹭文楷-诗句集.png`](./specimens/汀鹭文楷-诗句集.png) —— 五条汀鹭诗句竖排成页
- [`assets/sponsor-wechat.png`](./assets/sponsor-wechat.png) —— 作者的微信支付赞助图
- [`SHA256SUMS.txt`](./SHA256SUMS.txt) —— 全仓文件的实测哈希
- [`README.en.md`](./README.en.md) —— English version

GitHub 会从二级以上标题自动生成大纲，点开文件右上角的 Outline 就能跳章节，所以这里没有再手抄一份容易过期的目录。

## 遇到问题去哪找人

缺字、竖排标点不对、某款软件里显示异常：请到 [Issues](https://github.com/Euphrosina/TingLuWenKai/issues) 说一声，附上系统、软件名与一句能复现的文字，会比一句「不显示」好用得多。本仓库只管收录与样张，字形本身的修改建议更适合直接找作者穗穗念。

## 许可与授权

字体由穗穗念制作，Copyright (c) 2026 穗穗念 (QQ: 3633190269)，采用 [SIL Open Font License 1.1](./OFL.txt)，并声明保留字名「汀鹭文楷」「TingLuWenKai」。

按 OFL 的要求：不得单独出售字体本身；分发时须附上版权声明与许可全文；修改版不得使用保留字名；衍生字体也须以 OFL 1.1 授权。许可全文与作者写的字段说明都随仓库附带，字体内 `name` 表也写入了署名与许可描述。

README、样张、渲染脚本与 `.gitattributes` 由本仓库维护，可随仓库一起引用；样张是用字体排出来的文档，按 OFL 不受字体许可约束。赞助图由作者提供，仅作赞助入口展示。

## 参考

- [About READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)
- [Basic writing and formatting syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)
- [SIL Open Font License 1.1](https://openfontlicense.org/)
- [字体预览图（样张）规范](./specimens/样张说明.md)

---

**English summary.** TingLuWenKai is a handwritten Chinese Kai typeface by 穗穗念, named after a line from Su Shi's 《行香子·过七里濑》. Two static weights (Light and Regular), 29,063 glyphs / 29,093 codepoints, UPM 1000, full-width advance 1000, and `vert` / `vrt2` features with 31 vertical-punctuation substitutions. No Extension B or Hangul. Licensed under SIL OFL 1.1 with Reserved Font Names 「汀鹭文楷」 and "TingLuWenKai"; this repository redistributes the original TTFs unchanged, with the license text, the author's metadata notes, three specimens and the author's WeChat Pay sponsorship image. Full details in [README.en.md](./README.en.md).
