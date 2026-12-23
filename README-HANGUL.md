# 汀鹭文楷 · 韩文补全版

汉字与 한글 同坐一列，硬笔楷书，同一支笔。

`v1.2.1` 的两枚字体 `TingLuWenKai Hangul`（Regular / Light），把韩文整段请进来：11,172 枚预组合音节 U+AC00–D7A3，加上 94 枚兼容 Jamo，共 11,266 个码位。两枚都由 29,093 码位变成 40,359 码位，步进统一 1000，与汉字同占一格。

谚文轮廓来自 **LXGW WenKai KR**，Klee One 硬笔楷书一脉；Regular 与 Light 各配同名字重。两路源与基底同为 UPM 1000、全角步进 1000，所以一根线没缩放，只按字面中心轻轻平移。

原先那两枚一个字节没动；想要原来的样子，装 `TingLuWenKai-Regular.ttf` 或 `TingLuWenKai-Light.ttf` 就好。

## 长什么样

![韩文补全版主样张](./specimens/specimen-hangul-main.png)

![谚文与音节](./specimens/specimen-hangul-jamo.png)

![改前改后](./specimens/specimen-hangul-compare.png)

放进「한 鹭」并排看，字面留白、重心与笔画气质是一路的。

## 装进系统

把 `fonts/` 里两枚 `.ttf` 双击安装即可。网页里写：

```css
body { font-family: "TingLuWenKai Hangul", "TingLuWenKai", serif; }
```

竖排用 `writing-mode: vertical-rl`；原有的 `vert` / `vrt2` 会把中文标点换成竖排形式，韩文竖排要手动排。

## 几句实话

- 上游谚文是硬笔等线手写体，笔画粗细比楷体汉字均匀；气质同路，汉字的提按顿挫不会复制到谚文上
- 没有 Jamo 组合用的 GSUB 规则，靠预组合音节显示韩文
- 扩展 B 与 Hangul 之外的文字仍未补，私用区那 80 个码位照旧
- 兼容 Jamo 只有 94 枚，是上游所给的全部；扩展 Jamo 区段不在此版覆盖内

技术细节与验收数字在 [HANGUL-BRANCH.md](./HANGUL-BRANCH.md)，来源与许可台账在 [HANGUL-NOTICES.md](./HANGUL-NOTICES.md)，可复现脚本在 `scripts/`。
