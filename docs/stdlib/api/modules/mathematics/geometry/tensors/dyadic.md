# mathematics/geometry/tensors/dyadic.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 二进有理数、网格和两类误差 {#api-681e1f826c79b3948ef1}

源码：`src/stdlib/mathematics/geometry/tensors/dyadic.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/dyadic.el#L1)

精度 p 指定数学上的 2^p，与目标地址单元和运行时数位的基数无关。

## dyadicGridHeight {#api-150df5479594559db3ac}

源码：`src/stdlib/mathematics/geometry/tensors/dyadic.el:15` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/dyadic.el#L15)

返回使 2^h × value 为整数的最小非负整数 h。分母含奇素因子时返回 nil。

```el-signature
export fn dyadicGridHeight(value: Number): Number | nil_t
```

**返回类型**：[`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4) | [`nil_t`](../../../language/values.md#api-86357ad50ef0535f6333)

### 示例：求八分之三所在的网格高度

```el
import { dyadicGridHeight } from "el:mathematics/geometry/tensors/dyadic.el"
let height = dyadicGridHeight(Number(3) / 8)
```

## isDyadic {#api-caefd7e7f801607a5e57}

源码：`src/stdlib/mathematics/geometry/tensors/dyadic.el:35` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/dyadic.el#L35)

判断数值是否为分母为二的幂的二进有理数。

```el-signature
export fn isDyadic(value: Number): Bool
```

**返回类型**：[`Bool`](../../../language/values.md#api-3f0af31783849ef30c6e)

### 示例：判断分数是否为二进有理数

```el
import { isDyadic } from "el:mathematics/geometry/tensors/dyadic.el"
let ok = isDyadic(Number(3) / 8)
```

## ModularSplit {#api-1d3f26c5c2f0d916ecad}

源码：`src/stdlib/mathematics/geometry/tensors/dyadic.el:43` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/dyadic.el#L43)

残差分解为高位整倍数部分 high 与低位残差部分 low 的结果对。

```el-signature
export @assign(mode: "copy") class ModularSplit
```

### 示例：构造高位与低位残差对

```el
import { ModularSplit } from "el:mathematics/geometry/tensors/dyadic.el"
let split = ModularSplit(8, Number(1) / 8)
```

## DyadicScale {#api-baabd9ea4f97505e670d}

源码：`src/stdlib/mathematics/geometry/tensors/dyadic.el:61` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/dyadic.el#L61)

在同一精度上复用网格、模数与低位容差。精度必须为非负整数。

```el-signature
export @assign(mode: "copy") class DyadicScale
```

### 示例：在给定精度下分解残差

```el
import { DyadicScale } from "el:mathematics/geometry/tensors/dyadic.el"
let scale = DyadicScale(3)
let parts = scale.split(Number(1) / 9)
```

## withinDyadicGrowth {#api-2656464e85b7358a6286}

源码：`src/stdlib/mathematics/geometry/tensors/dyadic.el:147` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/dyadic.el#L147)

对两个非负整数和正有理数 rate，精确判定 target ≤ source × 2^rate。无需构造以分母为指数的巨整数。

```el-signature
export fn withinDyadicGrowth(target: Number, source: Number, rate: Number): Bool
```

**返回类型**：[`Bool`](../../../language/values.md#api-3f0af31783849ef30c6e)

### 示例：检查目标规模是否满足增长约束

```el
import { withinDyadicGrowth } from "el:mathematics/geometry/tensors/dyadic.el"
let allowed = withinDyadicGrowth(4, 2, 1)
```

## withinTensorCopyBudget {#api-1b6a5a94cf7bd3ed02f7}

源码：`src/stdlib/mathematics/geometry/tensors/dyadic.el:168` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/dyadic.el#L168)

精确判定 copies ≤ 2^(epsilon × power)。

```el-signature
export fn withinTensorCopyBudget(copies: Number, power: Number, epsilon: Number): Bool
```

**返回类型**：[`Bool`](../../../language/values.md#api-3f0af31783849ef30c6e)

### 示例：检查三次幂下的副本预算

```el
import { withinTensorCopyBudget } from "el:mathematics/geometry/tensors/dyadic.el"
let allowed = withinTensorCopyBudget(2, 3, Number(1) / 2)
```
