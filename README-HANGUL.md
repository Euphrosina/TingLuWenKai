# 汀鹭文楷 · 韩文补全版

汉字与 한글 同坐一列，圆头配圆头，谁也不换笔。

`v1.200` 添了两枚字体 `TingLuWenKai Hangul`（Regular / Light），把韩文整段请进来：11,172 枚预组合音节 U+AC00–D7A3，加上 Jamo、兼容字母与扩展共 451 个码位。两枚都由 29,093 码位变成 40,716 码位，步进统一 1000，与汉字同占一格。

原先那两枚一个字节没动；想要原来的样子，装 `TingLuWenKai-Regular.ttf` 或 `TingLuWenKai-Light.ttf` 就好。

## 长什么样

![韩文补全版主样张](./specimens/specimen-hangul-main.png)

![谚文与音节](./specimens/specimen-hangul-jamo.png)

![改前改后](./specimens/specimen-hangul-compare.png)

韩文轮廓做过几何圆化：平切的笔画端面换成半圆帽，近直角磨成圆角，端头与楷体中文的收笔是同一量级；字腔、部件位置与笔画骨架照源保留。放进「한 鹭」并排看，不会一方头配一圆头。

## 装进系统

把 `fonts/` 里两枚 `.ttf` 双击安装即可。网页里写：

```css
body { font-family: "TingLuWenKai Hangul", "TingLuWenKai", serif; }
```

竖排用 `writing-mode: vertical-rl`；原有的 `vert` / `vrt2` 会把中文标点换成竖排形式，韩文竖排要手动排。

## 几句实话

- 韩文骨架只有一档，Regular 与 Light 共用；两枚的差别在中文与西文的笔画轻重
- 没有 Jamo 组合用的 GSUB 规则；字母按全角占位，靠预组合音节显示韩文
- 扩展 B 与 Hangul 之外的文字仍未补，私用区那 80 个码位照旧
- 圆头来自几何圆化，不是另找了一套天生圆体的韩文字库

技术细节与验收数字在 [HANGUL-BRANCH.md](./HANGUL-BRANCH.md)，来源与许可台账在 [HANGUL-NOTICES.md](./HANGUL-NOTICES.md)，可复现脚本在 `scripts/`。
