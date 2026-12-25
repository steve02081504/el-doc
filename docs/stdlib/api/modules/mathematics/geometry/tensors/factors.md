# mathematics/geometry/tensors/factors.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 局部因子分解与求值 {#api-bc5869ae295212ff7b86}

源码：`src/stdlib/mathematics/geometry/tensors/factors.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/factors.el#L1)

定义纯张量的有序局部因子链 TensorFactors、半环求值，以及沿站点重分组和局部映射的提升与拉回。

## TensorFactors {#api-64c367c9f12cae26d5d6}

源码：`src/stdlib/mathematics/geometry/tensors/factors.el:22` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/factors.el#L22)

纯张量的有限有序局部因子分解，末端以半环常数结束以支持空积与零张量。

```el-signature
export data TensorFactors<S: Type(0), X: Type(0), K: Type(0), layout: TensorLayout(S, X)>: Type(0)
```

### 示例：构造常值局部因子链

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorFactors } from "el:mathematics/geometry/tensors/factors.el"
fn demo(S: Type(0), X: Type(0), K: Type(0), layout: TensorLayout(S, X), value: K): TensorFactors(S, X, K, layout) =>
	TensorFactors.constant(S, X, K, layout, value)
```

## tensorFactorValue {#api-21a939b2a85d923ed412}

源码：`src/stdlib/mathematics/geometry/tensors/factors.el:36` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/factors.el#L36)

按书写顺序在给定半环上计算局部因子链在指标 x 处的乘积值。

```el-signature
export fn tensorFactorValue(S: Type(0), X: Type(0), K: Type(0), scalar: Semiring(K), layout: TensorLayout(S, X),
	factors: TensorFactors(S, X, K, layout), x: X): K
```

**返回类型**：`K`

未解析：`K`

### 示例：在指标处求值局部因子链

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorFactors, tensorFactorValue } from "el:mathematics/geometry/tensors/factors.el"
fn demo(S: Type(0), X: Type(0), K: Type(0), scalar, layout: TensorLayout(S, X), factors: TensorFactors(S, X, K, layout), x: X): K =>
	tensorFactorValue(S, X, K, scalar, layout, factors, x)
```

## tensorFactorsLift {#api-9fde506994aa54871e47}

源码：`src/stdlib/mathematics/geometry/tensors/factors.el:56` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/factors.el#L56)

沿相容的站点映射 move 与指标拉回 pull 将局部因子链提升到目标布局。

```el-signature
export fn tensorFactorsLift(S: Type(0), T: Type(0), X: Type(0), Y: Type(0), K: Type(0),
	source: TensorLayout(S, X), target: TensorLayout(T, Y), move: S -> T, pull: Y -> X,
	compatible: fn(site: S, a: Y, b: Y, same: target.agree(move(site), a, b)): source.agree(site, pull(a), pull(b)),
	factors: TensorFactors(S, X, K, source)): TensorFactors(T, Y, K, target)
```

**返回类型**：[`TensorFactors`](factors.md#api-64c367c9f12cae26d5d6)(`T`, `Y`, `K`, `target`)

未解析：`T`、`Y`、`K`、`target`

### 示例：沿相容站点映射提升局部因子链

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorFactors, tensorFactorsLift } from "el:mathematics/geometry/tensors/factors.el"
fn demo(S: Type(0), T: Type(0), X: Type(0), Y: Type(0), K: Type(0),
	source: TensorLayout(S, X), target: TensorLayout(T, Y), move: S -> T, pull: Y -> X,
	compatible: fn(site: S, a: Y, b: Y, same: target.agree(move(site), a, b)): source.agree(site, pull(a), pull(b)),
	factors: TensorFactors(S, X, K, source)): TensorFactors(T, Y, K, target) =>
	tensorFactorsLift(S, T, X, Y, K, source, target, move, pull, compatible, factors)
```

## tensorFactorsLiftValue {#api-db33b8b49aace9291929}

源码：`src/stdlib/mathematics/geometry/tensors/factors.el:80` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/factors.el#L80)

提升后的因子链在 y 处的求值等于原因子链在 pull(y) 处的求值。

```el-signature
export fn tensorFactorsLiftValue(S: Type(0), T: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), target: TensorLayout(T, Y), move: S -> T, pull: Y -> X,
	compatible: fn(site: S, a: Y, b: Y, same: target.agree(move(site), a, b)): source.agree(site, pull(a), pull(b)),
	factors: TensorFactors(S, X, K, source), y: Y):
```

### 示例：证明提升后的因子链保持求值不变

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorFactors, tensorFactorsLiftValue } from "el:mathematics/geometry/tensors/factors.el"
fn demo(S: Type(0), T: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), target: TensorLayout(T, Y), move: S -> T, pull: Y -> X,
	compatible: fn(site: S, a: Y, b: Y, same: target.agree(move(site), a, b)): source.agree(site, pull(a), pull(b)),
	factors: TensorFactors(S, X, K, source), y: Y) =>
	tensorFactorsLiftValue(S, T, X, Y, K, scalar, source, target, move, pull, compatible, factors, y)
```

## tensorFactorsPull {#api-f503886e327c81f1b5ed}

源码：`src/stdlib/mathematics/geometry/tensors/factors.el:107` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/factors.el#L107)

保持站点不变，将局部因子链沿局部指标映射 pull 拉回到目标布局。

```el-signature
export fn tensorFactorsPull(S: Type(0), X: Type(0), Y: Type(0), K: Type(0),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), pull: Y -> X,
	actsLocally: TensorLocal(S, Y, X, target, source, pull), factors: TensorFactors(S, X, K, source)): TensorFactors(S, Y, K, target)
```

**返回类型**：[`TensorFactors`](factors.md#api-64c367c9f12cae26d5d6)(`S`, `Y`, `K`, `target`)

未解析：`S`、`Y`、`K`、`target`

### 示例：沿局部映射拉回局部因子链

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorLocal } from "el:mathematics/geometry/tensors/locality.el"
import { TensorFactors, tensorFactorsPull } from "el:mathematics/geometry/tensors/factors.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), pull: Y -> X,
	actsLocally: TensorLocal(S, Y, X, target, source, pull), factors: TensorFactors(S, X, K, source)): TensorFactors(S, Y, K, target) =>
	tensorFactorsPull(S, X, Y, K, source, target, pull, actsLocally, factors)
```

## tensorFactorsPullValue {#api-40ba7cfa575cf9d6d3cd}

源码：`src/stdlib/mathematics/geometry/tensors/factors.el:124` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/factors.el#L124)

拉回后的因子链在 y 处的求值等于原因子链在 pull(y) 处的求值。

```el-signature
export fn tensorFactorsPullValue(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), pull: Y -> X,
	actsLocally: TensorLocal(S, Y, X, target, source, pull), factors: TensorFactors(S, X, K, source), y: Y):
```

### 示例：证明拉回后的因子链保持求值不变

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorLocal } from "el:mathematics/geometry/tensors/locality.el"
import { TensorFactors, tensorFactorsPullValue } from "el:mathematics/geometry/tensors/factors.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), target: TensorLayout(S, Y), pull: Y -> X,
	actsLocally: TensorLocal(S, Y, X, target, source, pull), factors: TensorFactors(S, X, K, source), y: Y) =>
	tensorFactorsPullValue(S, X, Y, K, scalar, source, target, pull, actsLocally, factors, y)
```
