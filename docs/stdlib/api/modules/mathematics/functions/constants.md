# mathematics/functions/constants.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 数学常量与近似区间 {#api-e5d9653514d2e200f1bf}

源码：`src/stdlib/mathematics/functions/constants.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/constants.el#L1)



## tau {#api-2e6656104ad4f45ef310}

源码：`src/stdlib/mathematics/functions/constants.el:16` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/constants.el#L16)

整周的弧度数，等于两倍圆周率。

```el-signature
export let tau: Number = Number(2) * pi
```

**类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：求四分之一周的弧度

```el
import { tau } from "el:mathematics/functions/constants.el"
let result = tau / 4
```

## goldenRatio {#api-76a306061bc39f18ef2f}

源码：`src/stdlib/mathematics/functions/constants.el:24` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/constants.el#L24)

黄金比例，等于一加根号五再除以二。

```el-signature
export let goldenRatio: Number = (Number(1) + sqrt(5)) / 2
```

**类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：按黄金比例计算长边

```el
import { goldenRatio } from "el:mathematics/functions/constants.el"
let result = 10 * goldenRatio
```

## radiansPerDegree {#api-1a0ac9b333f870f5399e}

源码：`src/stdlib/mathematics/functions/constants.el:32` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/constants.el#L32)

一度对应的弧度数。

```el-signature
export let radiansPerDegree: Number = pi / 180
```

**类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：把直角换算为弧度

```el
import { radiansPerDegree } from "el:mathematics/functions/constants.el"
let result = 90 * radiansPerDegree
```

## radiansPerArcminute {#api-c9455ae5f1450d4258c9}

源码：`src/stdlib/mathematics/functions/constants.el:40` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/constants.el#L40)

一角分对应的弧度数。

```el-signature
export let radiansPerArcminute: Number = radiansPerDegree / 60
```

**类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：把三十角分换算为弧度

```el
import { radiansPerArcminute } from "el:mathematics/functions/constants.el"
let result = 30 * radiansPerArcminute
```

## radiansPerArcsecond {#api-c6b39c850c54e460a941}

源码：`src/stdlib/mathematics/functions/constants.el:48` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/constants.el#L48)

一角秒对应的弧度数。

```el-signature
export let radiansPerArcsecond: Number = radiansPerArcminute / 60
```

**类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：把五角秒换算为弧度

```el
import { radiansPerArcsecond } from "el:mathematics/functions/constants.el"
let result = 5 * radiansPerArcsecond
```

## standardNormalDensityAtZero {#api-9d94f4f9be64e5f825e5}

源码：`src/stdlib/mathematics/functions/constants.el:56` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/constants.el#L56)

标准正态分布在零点的概率密度。

```el-signature
export let standardNormalDensityAtZero: Number = invsqrt(Number(2) * pi)
```

**类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：取密度峰值

```el
import { standardNormalDensityAtZero } from "el:mathematics/functions/constants.el"
let result = standardNormalDensityAtZero
```

## equalTemperedSemitoneRatio {#api-6b5cc334dcaae6038d13}

源码：`src/stdlib/mathematics/functions/constants.el:64` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/constants.el#L64)

十二平均律中上行一个半音的频率比。

```el-signature
export let equalTemperedSemitoneRatio: Number = Number(2) ^ (Number(1) / 12)
```

**类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：从 440 赫兹上行一个半音

```el
import { equalTemperedSemitoneRatio } from "el:mathematics/functions/constants.el"
let result = 440 * equalTemperedSemitoneRatio
```

## eulerNumber {#api-393326230920c68244b1}

源码：`src/stdlib/mathematics/functions/constants.el:73` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/constants.el#L73)

返回自然对数的底的包围区间，要求正的有限有理数精度参数。

```el-signature
export fn eulerNumber(epsilon: Number): Interval
```

**返回类型**：[`Interval`](../../../types.md#api-885ddd4df060d6fa20e9)

### 示例：求 e 的包围区间

```el
import { eulerNumber } from "el:mathematics/functions/constants.el"
let result = eulerNumber(1e-8)
```

## lnTwo {#api-2dfddc0dc586b3506f22}

源码：`src/stdlib/mathematics/functions/constants.el:81` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/constants.el#L81)

返回二的自然对数的包围区间，要求正的有限有理数精度参数。

```el-signature
export fn lnTwo(epsilon: Number): Interval
```

**返回类型**：[`Interval`](../../../types.md#api-885ddd4df060d6fa20e9)

### 示例：估计翻倍所需的连续增长量

```el
import { lnTwo } from "el:mathematics/functions/constants.el"
let result = lnTwo(1e-8)
```

## lnTen {#api-6bc2664c89164e216bb6}

源码：`src/stdlib/mathematics/functions/constants.el:89` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/constants.el#L89)

返回十的自然对数的包围区间，要求正的有限有理数精度参数。

```el-signature
export fn lnTen(epsilon: Number): Interval
```

**返回类型**：[`Interval`](../../../types.md#api-885ddd4df060d6fa20e9)

### 示例：取十的自然对数区间

```el
import { lnTen } from "el:mathematics/functions/constants.el"
let result = lnTen(1e-8)
```

## log2Ten {#api-2da14af068a4d2729e4d}

源码：`src/stdlib/mathematics/functions/constants.el:97` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/constants.el#L97)

返回以二为底的十的对数的包围区间，要求正的有限有理数精度参数。

```el-signature
export fn log2Ten(epsilon: Number): Interval
```

**返回类型**：[`Interval`](../../../types.md#api-885ddd4df060d6fa20e9)

### 示例：估计每个十进制数位的信息量

```el
import { log2Ten } from "el:mathematics/functions/constants.el"
let result = log2Ten(1e-8)
```
