# mathematics/geometry/tensors/pure.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 纯张量及其封闭性质 {#api-89ad4cc740aae71ec159}

源码：`src/stdlib/mathematics/geometry/tensors/pure.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/pure.el#L1)

定义纯张量命题 IsTensorPure、因子串接乘法与逐点张量积，并证明常值、单站点、拉回、逐点乘与逐点积保持纯性。

## tensorFactorsMultiply {#api-6249009ac660b3bb0705}

源码：`src/stdlib/mathematics/geometry/tensors/pure.el:47` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/pure.el#L47)

按左右顺序串接两条局部因子链，无需乘法交换律。

```el-signature
export fn tensorFactorsMultiply(S: Type(0), X: Type(0), K: Type(0), scalar: Semiring(K), layout: TensorLayout(S, X),
	left: TensorFactors(S, X, K, layout), right: TensorFactors(S, X, K, layout)): TensorFactors(S, X, K, layout)
```

**返回类型**：[`TensorFactors`](factors.md#api-64c367c9f12cae26d5d6)(`S`, `X`, `K`, `layout`)

未解析：`S`、`X`、`K`、`layout`

### 示例：按左右顺序串接两条局部因子链

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorFactors } from "el:mathematics/geometry/tensors/factors.el"
import { tensorFactorsMultiply } from "el:mathematics/geometry/tensors/pure.el"
fn demo(S: Type(0), X: Type(0), K: Type(0), scalar, layout: TensorLayout(S, X),
	left: TensorFactors(S, X, K, layout), right: TensorFactors(S, X, K, layout)): TensorFactors(S, X, K, layout) =>
	tensorFactorsMultiply(S, X, K, scalar, layout, left, right)
```

## tensorFactorsMultiplyValue {#api-559ea9e2d5feca3ff279}

源码：`src/stdlib/mathematics/geometry/tensors/pure.el:65` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/pure.el#L65)

串接后的局部因子链求值等于左右两条因子链求值之积。

```el-signature
export fn tensorFactorsMultiplyValue(S: Type(0), X: Type(0), K: Type(0), scalar: Semiring(K), layout: TensorLayout(S, X),
	left: TensorFactors(S, X, K, layout), right: TensorFactors(S, X, K, layout), x: X):
```

### 示例：展开串接因子链在指定指标处的乘积求值

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorFactors } from "el:mathematics/geometry/tensors/factors.el"
import { tensorFactorsMultiplyValue } from "el:mathematics/geometry/tensors/pure.el"
fn demo(S: Type(0), X: Type(0), K: Type(0), scalar, layout: TensorLayout(S, X),
	left: TensorFactors(S, X, K, layout), right: TensorFactors(S, X, K, layout), x: X) =>
	tensorFactorsMultiplyValue(S, X, K, scalar, layout, left, right, x)
```

## IsTensorPure {#api-70f3cee0d38a0876f9ff}

源码：`src/stdlib/mathematics/geometry/tensors/pure.el:92` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/pure.el#L92)

断言张量可表示为有限条局部因子的有序乘积。

```el-signature
export fn IsTensorPure(S: Type(0), X: Type(0), K: Type(0), scalar: Semiring(K), layout: TensorLayout(S, X), tensor: X -> K): Prop
```

**返回类型**：[`Prop`](../../../language/proofs.md#api-a376131941dc82f3eb3f)

### 示例：声明张量满足纯张量性质

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { IsTensorPure } from "el:mathematics/geometry/tensors/pure.el"
fn keep(S: Type(0), X: Type(0), K: Type(0), scalar, layout: TensorLayout(S, X),
	tensor: X -> K, pure: IsTensorPure(S, X, K, scalar, layout, tensor)): IsTensorPure(S, X, K, scalar, layout, tensor) => pure
```

## tensorPureConstant {#api-8656ce2c794e58ad605d}

源码：`src/stdlib/mathematics/geometry/tensors/pure.el:106` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/pure.el#L106)

任意常值张量都是纯张量。

```el-signature
export fn tensorPureConstant(S: Type(0), X: Type(0), K: Type(0), scalar: Semiring(K), layout: TensorLayout(S, X), value: K):
```

### 示例：证明常值张量是纯张量

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { IsTensorPure, tensorPureConstant } from "el:mathematics/geometry/tensors/pure.el"
fn demo(S: Type(0), X: Type(0), K: Type(0), scalar, layout: TensorLayout(S, X), value: K):
	IsTensorPure(S, X, K, scalar, layout, fn(x: X): K => value) =>
	tensorPureConstant(S, X, K, scalar, layout, value)
```

## tensorPureAt {#api-e94efdfe955ddd876a0f}

源码：`src/stdlib/mathematics/geometry/tensors/pure.el:125` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/pure.el#L125)

仅依赖单个站点的张量是纯张量。

```el-signature
export fn tensorPureAt(S: Type(0), X: Type(0), K: Type(0), scalar: Semiring(K), layout: TensorLayout(S, X),
	site: S, tensor: X -> K, depends: TensorAt(S, X, K, layout, site, tensor)):
```

### 示例：证明单站点依赖张量是纯张量

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorAt } from "el:mathematics/geometry/tensors/locality.el"
import { IsTensorPure, tensorPureAt } from "el:mathematics/geometry/tensors/pure.el"
fn demo(S: Type(0), X: Type(0), K: Type(0), scalar, layout: TensorLayout(S, X),
	site: S, tensor: X -> K, depends: TensorAt(S, X, K, layout, site, tensor)):
	IsTensorPure(S, X, K, scalar, layout, tensor) =>
	tensorPureAt(S, X, K, scalar, layout, site, tensor, depends)
```

## tensorPurePull {#api-d49ee316388a2a20ea85}

源码：`src/stdlib/mathematics/geometry/tensors/pure.el:146` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/pure.el#L146)

纯张量沿局部指标映射拉回后仍是纯张量。

```el-signature
export fn tensorPurePull(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), pull: Y -> X, local: TensorLocal(S, Y, X, target, source, pull),
	tensor: X -> K, pure: IsTensorPure(S, X, K, scalar, source, tensor)):
```

### 示例：沿局部指标映射拉回纯张量

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorLocal } from "el:mathematics/geometry/tensors/locality.el"
import { IsTensorPure, tensorPurePull } from "el:mathematics/geometry/tensors/pure.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), target: TensorLayout(S, Y), pull: Y -> X,
	local: TensorLocal(S, Y, X, target, source, pull), tensor: X -> K,
	pure: IsTensorPure(S, X, K, scalar, source, tensor)) =>
	tensorPurePull(S, X, Y, K, scalar, source, target, pull, local, tensor, pure)
```

## tensorPureMultiply {#api-d1622dfe3b55fb0b8941}

源码：`src/stdlib/mathematics/geometry/tensors/pure.el:173` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/pure.el#L173)

两个纯张量在同布局上逐点相乘仍是纯张量。

```el-signature
export fn tensorPureMultiply(S: Type(0), X: Type(0), K: Type(0), scalar: Semiring(K), layout: TensorLayout(S, X), a: X -> K, b: X -> K,
	left: IsTensorPure(S, X, K, scalar, layout, a), right: IsTensorPure(S, X, K, scalar, layout, b)):
```

### 示例：证明同布局两个纯张量的逐点积仍为纯张量

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { IsTensorPure, tensorPureMultiply } from "el:mathematics/geometry/tensors/pure.el"
fn demo(S: Type(0), X: Type(0), K: Type(0), scalar, layout: TensorLayout(S, X),
	a: X -> K, b: X -> K, left: IsTensorPure(S, X, K, scalar, layout, a),
	right: IsTensorPure(S, X, K, scalar, layout, b)) =>
	tensorPureMultiply(S, X, K, scalar, layout, a, b, left, right)
```

## tensorProduct {#api-ba90821d6174a361918d}

源码：`src/stdlib/mathematics/geometry/tensors/pure.el:203` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/pure.el#L203)

在配对指标 Pair(X, Y) 上构造两个张量的逐点张量积。

```el-signature
export fn tensorProduct(X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K), a: X -> K, b: Y -> K): Pair(X, Y) -> K
```

**返回类型**：[`Pair`](../../../../types.md#api-36ce7c312a10ef6e2b11)(`X`, `Y`) -> `K`

未解析：`X`、`Y`、`K`

### 示例：构造两个张量的逐点张量积

```el
import { Type } from "el:language/proofs.el"
import { tensorProduct } from "el:mathematics/geometry/tensors/pure.el"
fn demo(X: Type(0), Y: Type(0), K: Type(0), scalar, a: X -> K, b: Y -> K) =>
	tensorProduct(X, Y, K, scalar, a, b)
```

## tensorPureProduct {#api-a9ccdac17a19adaac97f}

源码：`src/stdlib/mathematics/geometry/tensors/pure.el:217` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/pure.el#L217)

两个纯张量的逐点张量积在配对布局上仍是纯张量。

```el-signature
export fn tensorPureProduct(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	first: TensorLayout(S, X), second: TensorLayout(S, Y), a: X -> K, b: Y -> K,
	left: IsTensorPure(S, X, K, scalar, first, a), right: IsTensorPure(S, Y, K, scalar, second, b)):
```

### 示例：证明配对布局上两个纯张量的逐点积仍为纯张量

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { IsTensorPure, tensorPureProduct } from "el:mathematics/geometry/tensors/pure.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar,
	first: TensorLayout(S, X), second: TensorLayout(S, Y), a: X -> K, b: Y -> K,
	left: IsTensorPure(S, X, K, scalar, first, a), right: IsTensorPure(S, Y, K, scalar, second, b)) =>
	tensorPureProduct(S, X, Y, K, scalar, first, second, a, b, left, right)
```
