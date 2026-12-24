# mathematics/functions/constants.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/mathematics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 数学常量 {#api-e5d9653514d2e200f1bf}

源码：`src/stdlib/mathematics/functions/constants.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/constants.el#L1)



## tau {#api-2e6656104ad4f45ef310}

源码：`src/stdlib/mathematics/functions/constants.el:20` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/constants.el#L20)

整周的弧度数，等于两倍圆周率。

```el-signature
export let tau: Digital = fullTurn
```

**类型**：[`Digital`](../../number/number.md#api-93327261a4bbd3d43fa0)

### 示例：求四分之一周的弧度

```el
import { tau } from "el:mathematics/functions/constants.el"
let result = tau / 4
```

## goldenRatio {#api-76a306061bc39f18ef2f}

源码：`src/stdlib/mathematics/functions/constants.el:27` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/constants.el#L27)

黄金比例，等于一加根号五再除以二。

```el-signature
export let goldenRatio: Digital = (1 + sqrt(5)) / 2
```

**类型**：[`Digital`](../../number/number.md#api-93327261a4bbd3d43fa0)

### 示例：按黄金比例计算长边

```el
import { goldenRatio } from "el:mathematics/functions/constants.el"
let result = 10 * goldenRatio
```

## radiansPerDegree {#api-1a0ac9b333f870f5399e}

源码：`src/stdlib/mathematics/functions/constants.el:34` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/constants.el#L34)

一度对应的弧度数。

```el-signature
export let radiansPerDegree: Digital = pi / 180
```

**类型**：[`Digital`](../../number/number.md#api-93327261a4bbd3d43fa0)

### 示例：把直角换算为弧度

```el
import { radiansPerDegree } from "el:mathematics/functions/constants.el"
let result = 90 * radiansPerDegree
```

## radiansPerArcminute {#api-c9455ae5f1450d4258c9}

源码：`src/stdlib/mathematics/functions/constants.el:41` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/constants.el#L41)

一角分对应的弧度数。

```el-signature
export let radiansPerArcminute: Digital = radiansPerDegree / 60
```

**类型**：[`Digital`](../../number/number.md#api-93327261a4bbd3d43fa0)

### 示例：把三十角分换算为弧度

```el
import { radiansPerArcminute } from "el:mathematics/functions/constants.el"
let result = 30 * radiansPerArcminute
```

## radiansPerArcsecond {#api-c6b39c850c54e460a941}

源码：`src/stdlib/mathematics/functions/constants.el:48` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/constants.el#L48)

一角秒对应的弧度数。

```el-signature
export let radiansPerArcsecond: Digital = radiansPerArcminute / 60
```

**类型**：[`Digital`](../../number/number.md#api-93327261a4bbd3d43fa0)

### 示例：把五角秒换算为弧度

```el
import { radiansPerArcsecond } from "el:mathematics/functions/constants.el"
let result = 5 * radiansPerArcsecond
```

## standardNormalDensityAtZero {#api-9d94f4f9be64e5f825e5}

源码：`src/stdlib/mathematics/functions/constants.el:55` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/constants.el#L55)

标准正态分布在零点的概率密度。

```el-signature
export let standardNormalDensityAtZero: Digital = invsqrt(fullTurn)
```

**类型**：[`Digital`](../../number/number.md#api-93327261a4bbd3d43fa0)

### 示例：取密度峰值

```el
import { standardNormalDensityAtZero } from "el:mathematics/functions/constants.el"
let result = standardNormalDensityAtZero
```

## equalTemperedSemitoneRatio {#api-6b5cc334dcaae6038d13}

源码：`src/stdlib/mathematics/functions/constants.el:62` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/functions/constants.el#L62)

十二平均律中上行一个半音的频率比。

```el-signature
export let equalTemperedSemitoneRatio: Digital = 2 ^ (1 / 12)
```

**类型**：[`Digital`](../../number/number.md#api-93327261a4bbd3d43fa0)

### 示例：从 440 赫兹上行一个半音

```el
import { equalTemperedSemitoneRatio } from "el:mathematics/functions/constants.el"
let result = 440 * equalTemperedSemitoneRatio
```
