# mathematics/geometry/tensors/finite-restriction.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 有限指标上的无枚举限制与预序 {#api-71389716d42c2cb2261d}

源码：`src/stdlib/mathematics/geometry/tensors/finite-restriction.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/finite-restriction.el#L1)

从有限指标推出有限支持，在无需站点枚举和可判定相等的条件下给出一般局部拉回、限制复合与限制预序。

## tensorContractionFinite {#api-d16ef8d06beaeb8e07ce}

源码：`src/stdlib/mathematics/geometry/tensors/finite-restriction.el:37` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/finite-restriction.el#L37)

在交换半环上，任意有限中间指标布局都满足收缩保纯律，无需站点类型有限。

```el-signature
export fn tensorContractionFinite(S: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	commute: fn(x: K, y: K): Eq(K, scalar.mul(x, y), scalar.mul(y, x)), middle: TensorLayout(S, Y), indices: FiniteIndex(Y)):
```

### 示例：构造有限中间指标布局上的收缩保纯律

```el
import { Type, Eq } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { tensorContractionFinite } from "el:mathematics/geometry/tensors/finite-restriction.el"
fn demo(S: Type(0), Y: Type(0), K: Type(0), scalar,
	commute: fn(x: K, y: K): Eq(K, scalar.mul(x, y), scalar.mul(y, x)),
	middle: TensorLayout(S, Y), indices) =>
	tensorContractionFinite(S, Y, K, scalar, commute, middle, indices)
```

## tensorFinitePullback {#api-fe62efe1d2eedd90f119}

源码：`src/stdlib/mathematics/geometry/tensors/finite-restriction.el:59` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/finite-restriction.el#L59)

对任意有限输入指标布局，局部指标映射导出的拉回都是张量限制。

```el-signature
export fn tensorFinitePullback(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), pull: Y -> X, local: TensorLocal(S, Y, X, target, source, pull),
	inputs: FiniteIndex(X), tensor: X -> K):
```

### 示例：在无需站点枚举时证明局部拉回构成张量限制

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorLocal } from "el:mathematics/geometry/tensors/locality.el"
import { tensorFinitePullback } from "el:mathematics/geometry/tensors/finite-restriction.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), target: TensorLayout(S, Y), pull: Y -> X,
	local: TensorLocal(S, Y, X, target, source, pull), inputs, tensor: X -> K) =>
	tensorFinitePullback(S, X, Y, K, scalar, source, target, pull, local, inputs, tensor)
```

## tensorRestrictionCompose {#api-94d67477f0a99980f47b}

源码：`src/stdlib/mathematics/geometry/tensors/finite-restriction.el:96` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/finite-restriction.el#L96)

在交换半环与有限中间指标上复合两次张量限制。

```el-signature
export fn tensorRestrictionCompose(S: Type(0), X: Type(0), Y: Type(0), Z: Type(0), K: Type(0), scalar: Semiring(K),
	commute: fn(x: K, y: K): Eq(K, scalar.mul(x, y), scalar.mul(y, x)),
	source: TensorLayout(S, X), middle: TensorLayout(S, Y), target: TensorLayout(S, Z), inputs: FiniteIndex(X), indices: FiniteIndex(Y),
	before: X -> K, between: Y -> K, after: Z -> K,
	step: IsTensorRestriction(S, X, Y, K, scalar, source, middle, inputs, before, between),
	nextStep: IsTensorRestriction(S, Y, Z, K, scalar, middle, target, indices, between, after)):
```

### 示例：复合两段有限指标上的张量限制

```el
import { Type, Eq } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { IsTensorRestriction } from "el:mathematics/geometry/tensors/restriction.el"
import { tensorRestrictionCompose } from "el:mathematics/geometry/tensors/finite-restriction.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), Z: Type(0), K: Type(0), scalar,
	commute: fn(x: K, y: K): Eq(K, scalar.mul(x, y), scalar.mul(y, x)),
	source: TensorLayout(S, X), middle: TensorLayout(S, Y), target: TensorLayout(S, Z),
	inputs, indices, before: X -> K, between: Y -> K, after: Z -> K,
	step: IsTensorRestriction(S, X, Y, K, scalar, source, middle, inputs, before, between),
	nextStep: IsTensorRestriction(S, Y, Z, K, scalar, middle, target, indices, between, after)) =>
	tensorRestrictionCompose(S, X, Y, Z, K, scalar, commute, source, middle, target, inputs, indices, before, between, after, step, nextStep)
```

## tensorRestrictionPreorder {#api-f2d2510cc436a99e8285}

源码：`src/stdlib/mathematics/geometry/tensors/finite-restriction.el:118` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/finite-restriction.el#L118)

在固定有限指标布局与交换半环上构造以“可限制到达”为序关系的预序结构。

```el-signature
export fn tensorRestrictionPreorder(S: Type(0), X: Type(0), K: Type(0), scalar: Semiring(K),
	commute: fn(x: K, y: K): Eq(K, scalar.mul(x, y), scalar.mul(y, x)), layout: TensorLayout(S, X), inputs: FiniteIndex(X)):
```

### 示例：构造固定布局上的张量限制预序

```el
import { Type, Eq } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { tensorRestrictionPreorder } from "el:mathematics/geometry/tensors/finite-restriction.el"
fn demo(S: Type(0), X: Type(0), K: Type(0), scalar,
	commute: fn(x: K, y: K): Eq(K, scalar.mul(x, y), scalar.mul(y, x)),
	layout: TensorLayout(S, X), inputs) =>
	tensorRestrictionPreorder(S, X, K, scalar, commute, layout, inputs)
```
