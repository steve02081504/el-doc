# random/distributions.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/random.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [Empirical.cdf](#api-3d0add73607b16ebfea1)
- [Empirical.quantile](#api-939b258fdd5510561ed6)

## 概率分布 {#api-d15723c8adebca381d1b}

源码：`src/stdlib/random/distributions.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/distributions.el#L1)

分布描述与随机源分开；任何实现 sample(drawBelow) 的值都可以交给随机源。
drawBelow(bound) 在 [0, bound) 内均匀抽取整数，只在本次调用内使用。

## DistributionDraw {#api-521d04b2b42411c00313}

源码：`src/stdlib/random/distributions.el:28` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/distributions.el#L28)

抽样时借用的均匀整数抽取函数；参数是大于零的整数，结果包含零、排除参数本身。

```el-signature
export let DistributionDraw: type = fn(bound: Number): Number
```

**类型**：[`type`](../../../../reference/language/types.md)

### 示例：把独立随机流包装成抽取函数

```el
import { DistributionDraw, Random } from "el:random/index.el"
let random = Random(72)
let draw: DistributionDraw = (bound: Number) => random.betweenExclusive(0, bound)
let faces = draw(6) + 1
```
预期结果：`faces` 是 1 到 6 的整数。

## Categorical {#api-4e8cc16bf3f75c0b3140}

源码：`src/stdlib/random/distributions.el:63` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/distributions.el#L63)

从有限候选中按非负精确有理权重抽取；重复候选分别按各自权重贡献概率。
权重必须与候选逐项对应且总权重大于零。构造时快照候选，抽样为 O(log n)。

```el-signature
export fn Categorical(element: type): type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

### 示例：抽取一个带权颜色

```el
import { rand, Categorical } from "el:random/index.el"
let color = rand.sample(Categorical<element: Text>(@["red", "blue"], @[1, 2]))
```

## Empirical {#api-ede731498323d70edc1f}

源码：`src/stdlib/random/distributions.el:111` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/distributions.el#L111)

按一个有限数值样本的观测频率构造分布。构造时复制并排序；重复值保留重数。

```el-signature
export @assign(mode: "shared") class Empirical
```

### 示例：查询经验分布的分位数

```el
import { Empirical } from "el:random/index.el"
let estimates = Empirical(@[8, 6, 8, 15])
let median = estimates.quantile(0.5)
```

## Empirical.cdf {#api-3d0add73607b16ebfea1}

源码：`src/stdlib/random/distributions.el:133` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/distributions.el#L133)

返回样本中不大于 value 的精确比例。

```el-signature
fn cdf(value: Number): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：求样本不超过阈值的比例

```el
import { Empirical } from "el:random/index.el"
let proportion = Empirical(@[8, 6, 8, 15]).cdf(8)
```
预期结果：`proportion` 为 3/4。

## Empirical.quantile {#api-939b258fdd5510561ed6}

源码：`src/stdlib/random/distributions.el:145` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/distributions.el#L145)

返回累计概率首次达到 probability 的取值；0 返回最小值，1 返回最大值。

```el-signature
fn quantile(probability: Number): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：求经验分布的中位数

```el
import { Empirical } from "el:random/index.el"
let median = Empirical(@[8, 6, 8, 15]).quantile(0.5)
```
预期结果：`median` 为 8。

## Normal {#api-0b3dd226c168dfa74871}

源码：`src/stdlib/random/distributions.el:162` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/distributions.el#L162)

在单位圆内拒绝抽样，并将样本变换为正态分布的数值近似。
sd 为零时得到位于 mean 的点分布。precision 约束数值变换的绝对误差，
不包含随机网格引入的离散化误差；gridBits 决定网格精度。

```el-signature
export @assign(mode: "shared") class Normal
```

### 示例：从标准正态分布抽样

```el
import { rand, Normal } from "el:random/index.el"
let sample = rand.sample(Normal(mean: 0, sd: 1))
```

## Mixture {#api-c5f2dce79813dcbdeaed}

源码：`src/stdlib/random/distributions.el:210` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/random/distributions.el#L210)

按精确权重先选分量，再用同一个抽取函数在分量内抽样。分量自身也可以是混合分布。

```el-signature
export fn Mixture(distribution: type): type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

### 示例：按权重混合两个点分布

```el
import { Random, Normal, Mixture } from "el:random/index.el"
let points = Mixture<distribution: Normal>(@[Normal(mean: 10, sd: 0), Normal(mean: 17, sd: 0)], @[1, 3])
let sample = Random(72).sample(points)
```
预期结果：`sample` 为 10 或 17，权重分别为 1 和 3。
