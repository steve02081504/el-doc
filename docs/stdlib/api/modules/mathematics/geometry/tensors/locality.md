# mathematics/geometry/tensors/locality.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 单站点依赖与局部映射 {#api-3438952aaa417580cf81}

源码：`src/stdlib/mathematics/geometry/tensors/locality.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/locality.el#L1)

定义只读取单个站点的张量分量命题 TensorAt、逐站点保持不可区分性的局部映射 TensorLocal 及其组合定律。

## TensorAt {#api-14bc81a2a98dc10340ca}

源码：`src/stdlib/mathematics/geometry/tensors/locality.el:21` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/locality.el#L21)

读出函数 read 仅依赖指定站点 site 的观测。

```el-signature
export fn TensorAt(S: Type(0), X: Type(0), K: Type(0), layout: TensorLayout(S, X), site: S, read: X -> K): Prop
```

**返回类型**：[`Prop`](../../../language/proofs.md#api-a376131941dc82f3eb3f)

### 示例：表达读出函数仅依赖单个站点

```el
import { Type, Prop } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorAt } from "el:mathematics/geometry/tensors/locality.el"
fn demo(S: Type(0), X: Type(0), K: Type(0), layout: TensorLayout(S, X), site: S, read: X -> K): Prop =>
	TensorAt(S, X, K, layout, site, read)
```

## TensorLocal {#api-6b07ed1ee8de86b1ada6}

源码：`src/stdlib/mathematics/geometry/tensors/locality.el:33` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/locality.el#L33)

指标变换 transform 在每个站点上都保持该站点的不可区分关系。

```el-signature
export fn TensorLocal(S: Type(0), X: Type(0), Y: Type(0), source: TensorLayout(S, X), target: TensorLayout(S, Y), transform: X -> Y): Prop
```

**返回类型**：[`Prop`](../../../language/proofs.md#api-a376131941dc82f3eb3f)

### 示例：表达指标变换为逐站点局部映射

```el
import { Type, Prop } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorLocal } from "el:mathematics/geometry/tensors/locality.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), source: TensorLayout(S, X), target: TensorLayout(S, Y), transform: X -> Y): Prop =>
	TensorLocal(S, X, Y, source, target, transform)
```

## tensorAtAtom {#api-fe9088fd5e7c4bd05ff3}

源码：`src/stdlib/mathematics/geometry/tensors/locality.el:44` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/locality.el#L44)

原子布局上任意读出函数都仅依赖其归属站点 owner。

```el-signature
export fn tensorAtAtom(S: Type(0), X: Type(0), K: Type(0), owner: S, read: X -> K):
```

### 示例：证明原子布局上的读出函数只依赖归属站点

```el
import { Type } from "el:language/proofs.el"
import { tensorAtAtom } from "el:mathematics/geometry/tensors/locality.el"
fn demo(S: Type(0), X: Type(0), K: Type(0), owner: S, read: X -> K) =>
	tensorAtAtom(S, X, K, owner, read)
```

## tensorAtAxis {#api-7b44769ea4839b4bfc04}

源码：`src/stdlib/mathematics/geometry/tensors/locality.el:58` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/locality.el#L58)

依赖轴布局中读取第 index 个坐标轴仅依赖其所在站点 placement(index)。

```el-signature
export fn tensorAtAxis(S: Type(0), I: Type(0), axes: fn(i: I): Type(0), placement: I -> S, index: I):
```

### 示例：证明依赖轴坐标读出仅依赖其所在站点

```el
import { Type } from "el:language/proofs.el"
import { tensorAtAxis } from "el:mathematics/geometry/tensors/locality.el"
fn demo(S: Type(0), I: Type(0), axes: fn(i: I): Type(0), placement: I -> S, index: I) =>
	tensorAtAxis(S, I, axes, placement, index)
```

## tensorAtCoordinate {#api-5a3a145899d991893f55}

源码：`src/stdlib/mathematics/geometry/tensors/locality.el:73` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/locality.el#L73)

同型轴布局中读取单个坐标仅依赖该轴所在站点。

```el-signature
export fn tensorAtCoordinate(S: Type(0), I: Type(0), X: Type(0), placement: I -> S, index: I):
```

### 示例：证明同型轴坐标读出仅依赖其所在站点

```el
import { Type } from "el:language/proofs.el"
import { tensorAtCoordinate } from "el:mathematics/geometry/tensors/locality.el"
fn demo(S: Type(0), I: Type(0), X: Type(0), placement: I -> S, index: I) =>
	tensorAtCoordinate(S, I, X, placement, index)
```

## tensorAtCombine {#api-2770e8d2529c56437d57}

源码：`src/stdlib/mathematics/geometry/tensors/locality.el:88` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/locality.el#L88)

同一站点上的两个局部读出经二元函数组合后仍仅依赖该站点。

```el-signature
export fn tensorAtCombine(S: Type(0), X: Type(0), K: Type(0), layout: TensorLayout(S, X), site: S, combine: fn(a: K, b: K): K,
	left: X -> K, right: X -> K, first: TensorAt(S, X, K, layout, site, left), second: TensorAt(S, X, K, layout, site, right)):
```

### 示例：组合同一站点上的两个局部读出

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorAt, tensorAtCombine } from "el:mathematics/geometry/tensors/locality.el"
fn demo(S: Type(0), X: Type(0), K: Type(0), layout: TensorLayout(S, X), site: S,
	combine: fn(a: K, b: K): K, left: X -> K, right: X -> K,
	first: TensorAt(S, X, K, layout, site, left), second: TensorAt(S, X, K, layout, site, right)) =>
	tensorAtCombine(S, X, K, layout, site, combine, left, right, first, second)
```

## tensorLocalId {#api-b6c9b25e6c16895f3220}

源码：`src/stdlib/mathematics/geometry/tensors/locality.el:104` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/locality.el#L104)

任意布局上的恒等变换都是局部映射。

```el-signature
export fn tensorLocalId(S: Type(0), X: Type(0), layout: TensorLayout(S, X)):
```

### 示例：构造任意布局上的恒等局部映射

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { tensorLocalId } from "el:mathematics/geometry/tensors/locality.el"
fn demo(S: Type(0), X: Type(0), layout: TensorLayout(S, X)) =>
	tensorLocalId(S, X, layout)
```

## tensorLocalCompose {#api-fc11a300aaae4e90bcdf}

源码：`src/stdlib/mathematics/geometry/tensors/locality.el:122` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/locality.el#L122)

两个局部映射的复合仍是局部映射。

```el-signature
export fn tensorLocalCompose(S: Type(0), X: Type(0), Y: Type(0), Z: Type(0),
	source: TensorLayout(S, X), middle: TensorLayout(S, Y), target: TensorLayout(S, Z),
	first: X -> Y, second: Y -> Z, before: TensorLocal(S, X, Y, source, middle, first), after: TensorLocal(S, Y, Z, middle, target, second)):
```

### 示例：复合两个逐站点局部映射

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorLocal, tensorLocalCompose } from "el:mathematics/geometry/tensors/locality.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), Z: Type(0),
	source: TensorLayout(S, X), middle: TensorLayout(S, Y), target: TensorLayout(S, Z),
	first: X -> Y, second: Y -> Z,
	before: TensorLocal(S, X, Y, source, middle, first), after: TensorLocal(S, Y, Z, middle, target, second)) =>
	tensorLocalCompose(S, X, Y, Z, source, middle, target, first, second, before, after)
```

## tensorLocalPair {#api-ebfebd70f398a1a49d90}

源码：`src/stdlib/mathematics/geometry/tensors/locality.el:142` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/locality.el#L142)

两个局部映射配对后仍是映入配对布局的局部映射。

```el-signature
export fn tensorLocalPair(S: Type(0), X: Type(0), Y: Type(0), Z: Type(0),
	source: TensorLayout(S, X), left: TensorLayout(S, Y), right: TensorLayout(S, Z),
	first: X -> Y, second: X -> Z, firstLocal: TensorLocal(S, X, Y, source, left, first), secondLocal: TensorLocal(S, X, Z, source, right, second)):
```

### 示例：将两个局部映射配对为积布局上的局部映射

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorLocal, tensorLocalPair } from "el:mathematics/geometry/tensors/locality.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), Z: Type(0),
	source: TensorLayout(S, X), left: TensorLayout(S, Y), right: TensorLayout(S, Z),
	first: X -> Y, second: X -> Z,
	firstLocal: TensorLocal(S, X, Y, source, left, first), secondLocal: TensorLocal(S, X, Z, source, right, second)) =>
	tensorLocalPair(S, X, Y, Z, source, left, right, first, second, firstLocal, secondLocal)
```

## tensorAtPull {#api-4f80c476dda458af7dcf}

源码：`src/stdlib/mathematics/geometry/tensors/locality.el:163` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/locality.el#L163)

将目标布局上的单站点读出沿局部映射拉回后仍仅依赖同一站点。

```el-signature
export fn tensorAtPull(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), source: TensorLayout(S, X), target: TensorLayout(S, Y),
	site: S, transform: X -> Y, read: Y -> K, actsLocally: TensorLocal(S, X, Y, source, target, transform), atTarget: TensorAt(S, Y, K, target, site, read)):
```

### 示例：沿局部映射拉回单站点读出

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorAt, TensorLocal, tensorAtPull } from "el:mathematics/geometry/tensors/locality.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), site: S, transform: X -> Y, read: Y -> K,
	actsLocally: TensorLocal(S, X, Y, source, target, transform), atTarget: TensorAt(S, Y, K, target, site, read)) =>
	tensorAtPull(S, X, Y, K, source, target, site, transform, read, actsLocally, atTarget)
```

## tensorLocalRegroup {#api-1d3ecb09535779be35d8}

源码：`src/stdlib/mathematics/geometry/tensors/locality.el:182` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/locality.el#L182)

沿站点合并映射重分组后，原有局部映射仍为局部映射。

```el-signature
export fn tensorLocalRegroup(S: Type(0), T: Type(0), X: Type(0), Y: Type(0),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), move: S -> T, transform: X -> Y, actsLocally: TensorLocal(S, X, Y, source, target, transform)):
```

### 示例：站点重分组后保持映射局部性

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorLocal, tensorLocalRegroup } from "el:mathematics/geometry/tensors/locality.el"
fn demo(S: Type(0), T: Type(0), X: Type(0), Y: Type(0),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), move: S -> T, transform: X -> Y,
	actsLocally: TensorLocal(S, X, Y, source, target, transform)) =>
	tensorLocalRegroup(S, T, X, Y, source, target, move, transform, actsLocally)
```

## tensorAtRegroup {#api-0c4848501126aed321a9}

源码：`src/stdlib/mathematics/geometry/tensors/locality.el:200` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/locality.el#L200)

沿站点合并映射重分组后，单站点读出归属到合并后的目标站点。

```el-signature
export fn tensorAtRegroup(S: Type(0), T: Type(0), X: Type(0), K: Type(0),
	layout: TensorLayout(S, X), move: S -> T, site: S, read: X -> K, depends: TensorAt(S, X, K, layout, site, read)):
```

### 示例：站点重分组后迁移单站点读出归属

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorAt, tensorAtRegroup } from "el:mathematics/geometry/tensors/locality.el"
fn demo(S: Type(0), T: Type(0), X: Type(0), K: Type(0),
	layout: TensorLayout(S, X), move: S -> T, site: S, read: X -> K,
	depends: TensorAt(S, X, K, layout, site, read)) =>
	tensorAtRegroup(S, T, X, K, layout, move, site, read, depends)
```
