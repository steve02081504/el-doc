# number/internal/pi-bounds.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/number.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 圆周率的有理上下界 {#api-ce719202261444167a77}

源码：`src/stdlib/number/internal/pi-bounds.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/internal/pi-bounds.el#L1)



## PiRefinement {#api-fdfc8e4fd28b8ecca985}

源码：`src/stdlib/number/internal/pi-bounds.el:55` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/internal/pi-bounds.el#L55)

复用反正切级数的计算状态。bounds 接收正的有理半宽，返回带 low、high 两个有理端点的 PiBounds。

```el-signature
export @assign(mode: "copy") class PiRefinement
```

### 示例：逐次缩小半宽

```el
import { PiRefinement } from "el:number/internal/pi-bounds.el"
let series = PiRefinement()
let coarse = series.bounds(Number(0.01).fraction())
let fine = series.bounds(Number(0.0001).fraction())
```
