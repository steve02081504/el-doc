# mathematics/geometry/tensors/layout.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 张量站点布局与构造子 {#api-c3ad74fc4bb885df4bce}

源码：`src/stdlib/mathematics/geometry/tensors/layout.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/layout.el#L1)

用逐站点不可区分等价关系、全体分离性与非空拼合公理描述张量指标在站点上的分布，并提供单站点、配对、依赖轴、同型轴、分组与重标构造。

## TensorLayout {#api-bab4de9b005ab34a7931}

源码：`src/stdlib/mathematics/geometry/tensors/layout.el:23` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/layout.el#L23)

站点类型 S 上指标类型 X 的分布布局，记录逐站点等价关系、全体分离性与样本拼合能力。

```el-signature
export data TensorLayout<S: Type(0), X: Type(0)>: Type(0)
```

### 示例：按布局读取站点不可区分命题

```el
import { Type, Prop } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
fn sameAt(S: Type(0), X: Type(0), layout: TensorLayout(S, X), site: S, x: X, y: X): Prop =>
	layout.agree(site, x, y)
```

## tensorLayoutAtom {#api-34cb0199018a414d01ba}

源码：`src/stdlib/mathematics/geometry/tensors/layout.el:42` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/layout.el#L42)

将整个指标类型 X 放置在单个站点 owner 上的原子布局。

```el-signature
export fn tensorLayoutAtom(S: Type(0), X: Type(0), owner: S): TensorLayout(S, X)
```

**返回类型**：[`TensorLayout`](layout.md#api-bab4de9b005ab34a7931)([`S`](../../../../types.md#api-9263835066e1a71d4c8d), [`X`](../../../../types.md#api-fcb576f69e6cb8dd868b))

### 示例：构造单站点原子布局

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout, tensorLayoutAtom } from "el:mathematics/geometry/tensors/layout.el"
fn demo(S: Type(0), X: Type(0), owner: S): TensorLayout(S, X) =>
	tensorLayoutAtom(S, X, owner)
```

## tensorLayoutPair {#api-1cfb160b5febf35f26a6}

源码：`src/stdlib/mathematics/geometry/tensors/layout.el:66` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/layout.el#L66)

将两个布局按站点配对组合，构成积指标 Pair(X, Y) 的布局。

```el-signature
export fn tensorLayoutPair(S: Type(0), X: Type(0), Y: Type(0), left: TensorLayout(S, X), right: TensorLayout(S, Y)): TensorLayout(S, Pair(X, Y))
```

**返回类型**：[`TensorLayout`](layout.md#api-bab4de9b005ab34a7931)([`S`](../../../../types.md#api-87624ec354a1dac6d333), [`Pair`](../../../../types.md#api-36ce7c312a10ef6e2b11)([`X`](../../../../types.md#api-b45ac9257541533116b8), [`Y`](../../../../types.md#api-e3c433cf0faa1cf52f1a)))

### 示例：组合两个布局为配对布局

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout, tensorLayoutPair } from "el:mathematics/geometry/tensors/layout.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), left: TensorLayout(S, X), right: TensorLayout(S, Y)) =>
	tensorLayoutPair(S, X, Y, left, right)
```

## tensorLayoutAxes {#api-8f2ad88d9d18a9c95857}

源码：`src/stdlib/mathematics/geometry/tensors/layout.el:113` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/layout.el#L113)

将一组依赖类型轴按 placement 分配到对应站点，构成依赖函数坐标空间的布局。

```el-signature
export fn tensorLayoutAxes(S: Type(0), I: Type(0), axes: fn(i: I): Type(0), placement: I -> S): TensorLayout(S, functionType(I, axes))
```

**返回类型**：[`TensorLayout`](layout.md#api-bab4de9b005ab34a7931)([`S`](../../../../types.md#api-b77110463b559e67dd03), `functionType`([`I`](../../../../types.md#api-4f36527246eb21d3f096), [`axes`](../../../../types.md#api-5866b1405ab0f394a150)))

未解析：`functionType`

### 示例：按分配函数构造依赖轴布局

```el
import { Type } from "el:language/proofs.el"
import { tensorLayoutAxes } from "el:mathematics/geometry/tensors/layout.el"
fn demo(S: Type(0), I: Type(0), axes: fn(i: I): Type(0), placement: I -> S) =>
	tensorLayoutAxes(S, I, axes, placement)
```

## tensorLayoutShared {#api-78d9057b3289fe9cfc8b}

源码：`src/stdlib/mathematics/geometry/tensors/layout.el:147` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/layout.el#L147)

将多个同型坐标轴按 placement 放置到站点上。

```el-signature
export fn tensorLayoutShared(S: Type(0), I: Type(0), X: Type(0), placement: I -> S): TensorLayout(S, I -> X)
```

**返回类型**：[`TensorLayout`](layout.md#api-bab4de9b005ab34a7931)(`S`, `I` -> `X`)

未解析：`S`、`I`、`X`

### 示例：构造多同型坐标轴布局

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout, tensorLayoutShared } from "el:mathematics/geometry/tensors/layout.el"
fn demo(S: Type(0), I: Type(0), X: Type(0), placement: I -> S): TensorLayout(S, I -> X) =>
	tensorLayoutShared(S, I, X, placement)
```

## tensorLayoutMap {#api-68c4de25dad09fe598c1}

源码：`src/stdlib/mathematics/geometry/tensors/layout.el:159` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/layout.el#L159)

沿站点映射 move 合并或重命名站点，新站点观察其原像上的全部坐标。

```el-signature
export fn tensorLayoutMap(S: Type(0), T: Type(0), X: Type(0), layout: TensorLayout(S, X), move: S -> T): TensorLayout(T, X)
```

**返回类型**：[`TensorLayout`](layout.md#api-bab4de9b005ab34a7931)([`T`](../../../../types.md#api-c02b6c30cf0ec336d3ca), [`X`](../../../../types.md#api-6ff58323cec59e860de0))

### 示例：沿站点映射重分组张量布局

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout, tensorLayoutMap } from "el:mathematics/geometry/tensors/layout.el"
fn demo(S: Type(0), T: Type(0), X: Type(0), layout: TensorLayout(S, X), move: S -> T): TensorLayout(T, X) =>
	tensorLayoutMap(S, T, X, layout, move)
```

## tensorLayoutReindex {#api-761203018fa270f42892}

源码：`src/stdlib/mathematics/geometry/tensors/layout.el:195` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/layout.el#L195)

沿指标等价关系将布局从 X 搬运到等价指标类型 Y。

```el-signature
export fn tensorLayoutReindex(S: Type(0), X: Type(0), Y: Type(0), layout: TensorLayout(S, X), indices: Equiv(Y, X)): TensorLayout(S, Y)
```

**返回类型**：[`TensorLayout`](layout.md#api-bab4de9b005ab34a7931)([`S`](../../../../types.md#api-bea2641f72f6033c508e), [`Y`](../../../../types.md#api-5c386618aa7bfa3c498b))

### 示例：沿指标等价关系重标张量布局

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout, tensorLayoutReindex } from "el:mathematics/geometry/tensors/layout.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), layout: TensorLayout(S, X), indices): TensorLayout(S, Y) =>
	tensorLayoutReindex(S, X, Y, layout, indices)
```
