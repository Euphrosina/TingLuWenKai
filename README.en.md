# TingLuWenKai · 汀鹭文楷

[中文版](./README.md) · English version

[![version 1.000](https://img.shields.io/badge/version-1.000-2f6f4f?style=flat-square)](./README.en.md#technical-specification) [![SIL OFL 1.1](https://img.shields.io/badge/license-SIL%20OFL%201.1-8f7a66?style=flat-square)](./OFL.txt) [![29,063 glyphs](https://img.shields.io/badge/glyphs-29%2C063-3b6ea5?style=flat-square)](./README.en.md#character-coverage) [![29,093 codepoints](https://img.shields.io/badge/codepoints-29%2C093-3b6ea5?style=flat-square)](./README.en.md#character-coverage) [![Hangul 11,266](https://img.shields.io/badge/Hangul-11%2C266-2f6f4f?style=flat-square)](./HANGUL-BRANCH.md) [![revised 2.000](https://img.shields.io/badge/revised-2.000-2f6f4f?style=flat-square)](./REVISED.md) [![40,329 codepoints](https://img.shields.io/badge/Hangul%20ed.-40%2C329-3b6ea5?style=flat-square)](./REVISED-HANGUL.md) [![2 static weights](https://img.shields.io/badge/weights-2-8f7a66?style=flat-square)](./README.en.md#the-two-files)

![Headline banner: warm paper, the family name on the left and 「鱼翻藻鉴，鹭点烟汀」 written vertically on the right, with a cinnabar seal](./assets/汀鹭文楷-题词头图.png)


A handwritten Chinese Kai typeface drawn by 穗穗念. Its name comes from Su Shi's line 「鱼翻藻鉴，鹭点烟汀」 — clear water like a mirror, fish leaping, egrets dotting the misty sandbank. The letterforms try to be just as light.

Following GitHub's own guidance on READMEs, this page first says what the project is, why it is useful, how to start, where to get help and who maintains it.

![Vertical-scroll specimen: Su Shi's 《行香子·过七里濑》 set vertically on warm paper, with a character-set overview, size ladder, reverse block and a close-up of 汀 and 鹭](./specimens/汀鹭文楷-书卷竖排风样张.png)

## What it is

Two static TrueType fonts, family `TingLuWenKai`, version 1.000, licensed under the SIL Open Font License 1.1. This repository collects the original files, the license text, the author's metadata notes, three specimens and the author's sponsorship image. **No outline and no font metadata field were changed** — the fonts are redistributed exactly as received.

## Why it is useful

CJK Unified Ideographs, Extension A, kana, bopomofo, Latin and punctuation share one set of metrics: UPM 1000, full-width advance 1000. The GSUB table carries `vert` and `vrt2` with 31 vertical-punctuation substitutions, so both horizontal and vertical setting hold up.

## The verse behind the name

> **鱼翻藻鉴，鹭点烟汀。**
>
> — Su Shi, 《行香子·过七里濑》 ("To the Tune of Xingxiangzi · Passing Qililai")

Clear water like a mirror, fish leaping; egrets dotting the misty sandbank. The name TingLuWenKai grows almost directly out of this line: 「鹭」 (egret) and 「汀」 (sandbank). The clean image and generous white space match the open, unhurried air of a Kai typeface. Eight characters are just enough for a repository motto or a specimen-page headline.

Paired with a short gloss, it stands on its own at the top of a README:

```text
汀鹭文楷 TingLuWenKai

鱼翻藻鉴，鹭点烟汀。

Of egrets on a sandbank: open strokes, a gentle temperament.
```

![Verse collection: five classical lines set vertically in TingLuWenKai, from Su Shi, Zhang Kejiu, Wu Wenying, Li Xun and Gu Kuang, with sources and notes below](./specimens/汀鹭文楷-诗句集.png)

### Four more lines

| Line | Source | Mood and use |
| :--- | :--- | :--- |
| 黄鹤矶头，白鹭汀洲，烟水共悠悠。 | Zhang Kejiu, 《寨儿令》 | More distant, a wide river-and-sky feeling; good as a longer introduction |
| 数树梨花，晚风吹堕半汀鹭。 | Wu Wenying, 《齐天乐》 | Pear blossom falling like egrets on a sandbank — the most pictorial, well suited to vertical previews |
| 下长汀，临深渡，惊起一行沙鹭。 | Li Xun, 《渔歌子》 | Full of motion, a line of egrets startled into flight; good for animated captions |
| 靃靡汀草碧，淋森鹭毛白。 | Gu Kuang, 《白鹭汀》 | The poem itself is titled "Egret Sandbank"; green grass against white feathers gives the strongest colour, though 靃靡 and 淋森 are rare characters |

Every character in the five lines, and in the full 《行香子·过七里濑》, lies within the font's 29,093 codepoints. No substitute glyphs and no second typeface were used; the vertical punctuation follows the font's own `vert` substitutions.

## Get the files

```bash
git clone https://github.com/Euphrosina/TingLuWenKai.git
cd TingLuWenKai
ls -lh fonts/
```

```text
fonts/TingLuWenKai-Regular.ttf   26M
fonts/TingLuWenKai-Light.ttf     26M
```

Install as usual: double-click on macOS (Font Book or `~/Library/Fonts/`), right-click → "Install for all users" on Windows (`C:\Windows\Fonts`), or copy into `~/.local/share/fonts/` and run `fc-cache -fv` on Linux. Restart the application if the old glyphs linger.

> [!NOTE]
> Both files are ordinary TrueType fonts at roughly 26 MB each, well under GitHub's 100 MB per-file limit, so Git LFS is not used. `.gitattributes` only marks fonts and images as binary.

## Hangul extension

Two more fonts, `TingLuWenKai-Hangul-Regular.ttf` and `TingLuWenKai-Hangul-Light.ttf`, bring 한글 into the same line as the Chinese: 11,172 precomposed syllables U+AC00–D7A3 plus 94 compatibility Jamo, 11,266 codepoints in all, every one at full-width advance 1000.

The Hangul outlines come from LXGW WenKai KR, the Korean edition of the Klee One–derived hard-pen Kai family; each weight is paired with the matching source weight. Both sources and the base are UPM 1000 with full-width advance 1000, so no scaling is applied — outlines are only shifted to the Chinese face centre. The original two TTFs are untouched.

![Hangul specimen](./specimens/specimen-hangul-main.png)

![Jamo and syllables](./specimens/specimen-hangul-jamo.png)

The upstream Hangul is an even-stroke hard-pen hand, so the Kai-style pressure modulation of the Chinese is not reproduced in Korean; no Jamo composition GSUB is included, precomposed syllables do the work. See [HANGUL-BRANCH.md](./HANGUL-BRANCH.md) for the numbers and [HANGUL-NOTICES.md](./HANGUL-NOTICES.md) for sources.

## Revised edition and revised Hangul

Two revised fonts, `TingLuWenKai-Revised-Regular.ttf` and `TingLuWenKai-Revised-Light.ttf` (each with WOFF2), carry internal version 2.000. Metadata, weight classes, cmap channels, vertical metrics and GPOS kerning were completed, and invalid hinting programs stripped. The face is tightened in the centre, horizontals slope ~2.2°, a slight ~1° shear is applied, and the face narrows (full-width advance 1000 → 955). The original two TTFs are untouched.

![Before / after · posture and face](./specimens/specimen-revised-compare.png)

On top of that, `TingLuWenKai-Revised-Hangul-Regular.ttf` and `-Light.ttf` add 11,266 Hangul codepoints (11,172 precomposed syllables plus 94 compatibility Jamo). The outlines come from LXGW WenKai KR, receive the same geometric transform as the revised Chinese, and land on the Chinese face centre (498, 379), all at advance 955. Both grow from 29,063 to 40,329 codepoints; 38 checks pass.

![Before / after · 한글 arrives](./specimens/specimen-hangul-before-after.png)

See [REVISED.md](./REVISED.md) and [REVISED-HANGUL.md](./REVISED-HANGUL.md) for details; source and license notes accompany [`OFL-REVISED.txt`](./OFL-REVISED.txt).

## First use

```html
<p style="font-family: 'TingLuWenKai', serif; font-size: 20px;">
  鱼翻藻鉴，鹭点烟汀。但远山长，云山乱，晓山青。
</p>
```

For vertical text, use `writing-mode: vertical-rl`; the font's `vert` feature supplies the vertical forms of commas, full stops, enumeration marks and quotation marks.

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

A small honesty: both files report `usWeightClass = 400` in `OS/2`; the subfamily names are Light and Regular. `bold` will be synthesised by the browser, not drawn from another outline.

## The two files

| File | Subfamily | Good for |
| :--- | :--- | :--- |
| `fonts/TingLuWenKai-Regular.ttf` | Regular | Body text, headings, small screen sizes |
| `fonts/TingLuWenKai-Light.ttf` | Light | Poetry and vertical setting that want a lighter touch |

Both share the same coverage: 29,093 codepoints and 29,063 glyphs. Only the stroke weight differs.

## Technical specification

| Item | Value |
| :--- | :--- |
| Format | TrueType, static single weight |
| Family / PostScript names | `TingLuWenKai` / `TingLuWenKai-Regular`, `TingLuWenKai-Light` |
| Version | 1.000 |
| unitsPerEm | 1000 |
| Glyphs | 29,063 |
| Codepoints | 29,093 |
| Full-width advance | 1000 |
| Vertical metrics | ascent 984 / descent -269 |
| GSUB features | `vert`, `vrt2` (31 substitutions) |
| Embedding | `fsType = 0`, unrestricted |
| License | SIL OFL 1.1, with Reserved Font Names |

## Character coverage

| Range | Count |
| :--- | ---: |
| CJK Unified Ideographs U+4E00–U+9FFF | 20,902 |
| Extension A U+3400–U+4DBF | 6,530 |
| Basic Latin U+0020–U+007E | 95 |
| Hiragana U+3040–U+309F | 83 |
| Katakana U+30A0–U+30FF | 86 |
| Bopomofo U+3100–U+312F | 37 |
| CJK punctuation U+3000–U+303F | 24 |
| Halfwidth and Fullwidth Forms U+FF00–U+FFEF | 108 |
| Compatibility Ideographs U+F900–U+FAFF | 21 |

**No Extension B and no Hangul syllables.** Very rare personal or place names may fall back to a tofu block; that is the source coverage, not a merge error. There are also 80 Private Use Area codepoints, which the specimens do not use to inflate the count.

## Specimens

Three sheets follow the [specimen specification](./specimens/样张说明.md), led by the **vertical-scroll style**: warm paper `#F3EAD7`, ink `#1E1A16`, notes `#5E5446`, cinnabar `#B83222`, and grain so light it disappears at thumbnail size.

| Sheet | What to check |
| :--- | :--- |
| [Main specimen](./specimens/汀鹭文楷-书卷竖排风样张.png) | Five blocks, full poem set vertically, 10–72 size ladder, real-outline close-up |
| [4:5 portrait preview](./specimens/汀鹭文楷-竖版预览.png) | Social sharing; both weights set 「一蓑烟雨任平生」 |
| [Reverse check](./specimens/汀鹭文楷-反向检验.png) | Light-on-dark at 10 and 12 logical pixels |
| [Verse collection](./specimens/汀鹭文楷-诗句集.png) | Five about egrets and sandbanks, set vertically with sources and notes |

Every glyph in the sheets is drawn by this font; no second typeface was mixed in. All four edges were checked pixel by pixel at a 9% safe margin with zero ink; the character-set overview lists only codepoints the font really has, with zero skipped glyphs. The vertical columns use the font's own `vert` mapping for 31 punctuation marks.

## Buy the author a coffee

![WeChat Pay sponsorship image: green background headed 推荐使用微信支付, a payment QR code, signed 穗穗念](./assets/sponsor-wechat.png)

The QR code is the author's own WeChat Pay face-to-face collection link (`wxp://`), reproduced unchanged: no redraw, no added border. Check that the recipient is 穗穗念 before scanning.

> [!NOTE]
> Sponsorship is entirely optional and unrelated to the license. The font is free to use, study, modify and redistribute under SIL OFL 1.1; a coffee buys no extra permission and changes no terms.

## A few things worth saying plainly

**Reserved Font Names.** The copyright line reads `with Reserved Font Name '汀鹭文楷', 'TingLuWenKai'`. Unmodified redistribution is fine, but a Modified Version may not use either name.

**Check upstream provenance.** The author's [field notes](./字段说明.txt) point out that if the font was derived from a third-party OFL family (LXGW WenKai, Noto / Source Han, Sarasa Gothic and so on), redistribution must also keep the upstream copyright lines and honour their reserved names. This repository only collects the original files and renders specimens; it speaks for no upstream party.

**Nothing was edited.** Copyright, trademark, manufacturer, designer, description of the name's origin, license text and `fsType = 0` were already written into the two TTFs by the author; MD5 values and a field self-check are in the notes. Hashes before and after upload match — verify with `sha256sum -c SHA256SUMS.txt`.

**Vertical setting was laid out by hand.** The specimen script in the specification only implements the standard single column; the vertical-scroll style and vertical columns follow the specification manually, with every check recorded in `specimens/样张自检.json`.

## What is in the repository

All links are relative, so they keep working after a clone.

- [`fonts/`](./fonts/) — the two original TTFs, untouched
- [`OFL.txt`](./OFL.txt) — full SIL OFL 1.1 text and copyright header
- [`字段说明.txt`](./字段说明.txt) — the author's metadata and self-check notes
- [`specimens/`](./specimens/) — three sheets, notes, self-check ledger and reproducible script
- [`assets/汀鹭文楷-题词头图.png`](./assets/汀鹭文楷-题词头图.png) — 2:1 headline banner for the first screen
- [`specimens/汀鹭文楷-诗句集.png`](./specimens/汀鹭文楷-诗句集.png) — five classical lines set vertically
- [`assets/sponsor-wechat.png`](./assets/sponsor-wechat.png) — the author's WeChat Pay image
- [`SHA256SUMS.txt`](./SHA256SUMS.txt) — measured hashes for every file
- [`README.md`](./README.md) — Chinese version

## Where to get help

Missing glyphs, vertical punctuation behaving oddly, or a particular application misbehaving: open an [Issue](https://github.com/Euphrosina/TingLuWenKai/issues) with the OS, application name and a reproducible line of text. This repository handles collection and specimens; suggestions about the outlines themselves belong with the author, 穗穗念.

## License

The font was drawn by 穗穗念, Copyright (c) 2026 穗穗念 (QQ: 3633190269), under the [SIL Open Font License 1.1](./OFL.txt), with Reserved Font Names 「汀鹭文楷」 and "TingLuWenKai".

Under the OFL: the font may not be sold by itself; redistributions must carry the copyright notice and license text; Modified Versions may not use the Reserved Font Names; derivatives must also be licensed under OFL 1.1. The license text and the author's field notes are attached, and the font's `name` table carries the attribution and license description.

The READMEs, specimens, rendering script and `.gitattributes` are maintained by this repository. Specimens are documents produced with the font and are not bound by the font license; the sponsorship image is provided by the author and shown only as a sponsorship entry point.

## References

- [About READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)
- [Basic writing and formatting syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)
- [SIL Open Font License 1.1](https://openfontlicense.org/)
