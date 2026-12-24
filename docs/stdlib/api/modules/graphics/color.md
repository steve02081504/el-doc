# graphics/color.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/graphics.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## RGBA 颜色与显示转换 {#api-40f4b296a7325345a09a}

源码：`src/stdlib/graphics/color.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/graphics/color.el#L1)

提供归一化颜色通道、透明度与显示颜色的打包和解包。

## Color {#api-c1d5a56b16eff8d185ac}

源码：`src/stdlib/graphics/color.el:38` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/graphics/color.el#L38)

宽精度归一化 RGBA 颜色值（`r`, `g`, `b`, `a: Number`），支持标准 `[0, 1]`、HDR 宽色域与百分比构造。

```el-signature
@assign(mode: "copy")
export class Color
```

### 示例：构造半透明的红色

```el
import { Color } from "el:graphics/color.el"
let red = Color(1, 0, 0, Number(1) / 2)
```
