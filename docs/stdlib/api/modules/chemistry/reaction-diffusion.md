# chemistry/reaction-diffusion.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/chemistry.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## N 维化学反应-扩散网格 {#api-345b246fabfce5283f9e}

源码：`src/stdlib/chemistry/reaction-diffusion.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/chemistry/reaction-diffusion.el#L1)

基于通用 N 维规则网格有限差分与 Strang 算子分裂，耦合局部刚性化学动力学求解器与时空波初始化。

## ReactionDiffusionGrid {#api-500ac0d1577a3531a19c}

源码：`src/stdlib/chemistry/reaction-diffusion.el:115` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/chemistry/reaction-diffusion.el#L115)

支持任意正维度与各向异性间距的反应-扩散网格，使用扁平交错缓冲与可复用拉普拉斯工作区。

```el-signature
export @assign(mode: "shared") class ReactionDiffusionGrid
```

### 示例：建立两种物质的二维网格

```el
import { ReactionDiffusionGrid } from "el:chemistry/reaction-diffusion.el"
let grid = ReactionDiffusionGrid(@[8, 8], 1, @[0.1, 0.05])
```
