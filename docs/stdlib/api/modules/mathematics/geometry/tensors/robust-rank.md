# mathematics/geometry/tensors/robust-rank.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 含整倍数误差与范数误差的切割秩估计 {#api-35dc7ed51de8228c7023}

源码：`src/stdlib/mathematics/geometry/tensors/robust-rank.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/robust-rank.el#L1)

所有比较均在有理数上完成。用对数项的整数上界换取保守的秩下界。

## robustCutRankBound {#api-4724f3734deab4eef721}

源码：`src/stdlib/mathematics/geometry/tensors/robust-rank.el:19` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/robust-rank.el#L19)

参数依次为目标切割秩 r、相对误差平方 u、近似张量的网格高度 b、整倍数误差精度 q。
要求 0 ≤ u < 1 且 q ≥ 1。输入摘要与张量的对应关系由调用者提供。

```el-signature
export fn robustCutRankBound(rank: Number, relativeSquared: Number, gridHeight: Number, precision: Number): Number
```

**返回类型**：[`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：从相对误差平方求保守秩下界

```el
import { robustCutRankBound } from "el:mathematics/geometry/tensors/robust-rank.el"
let bound = robustCutRankBound(16, Number(1) / 16, 2, 4)
```

## SharedIndexRankEstimate {#api-8c38e7528c7e553578ad}

源码：`src/stdlib/mathematics/geometry/tensors/robust-rank.el:45` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/robust-rank.el#L45)

由紧凑的共享指标乘积 Y 和稠密近似 Z 重算 Y = Z + G + E，估计 Z 在指定切割上的秩。
自动取 Z 所需的最小网格高度。要求 Z 的分母为二的幂并且 ‖E‖² < ‖Y‖²。空格式的秩直接取零。

```el-signature
export @assign(mode: "copy") class SharedIndexRankEstimate
```

### 示例：用精确展开的张量估计切割秩

```el
import { SharedIndexProduct, SharedIndex } from "el:mathematics/geometry/tensors/shared-indices.el"
import { SharedIndexRankEstimate } from "el:mathematics/geometry/tensors/robust-rank.el"
let network = SharedIndexProduct(2, @[SharedIndex(@[0, 1], 2)])
let estimate = SharedIndexRankEstimate(network, network.materialize(), @[0], 4)
```
