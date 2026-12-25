# mathematics/geometry/tensors/product-restriction.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 张量逐点积的局部限制核与闭包 {#api-dab4e1b750cf5e99f940}

源码：`src/stdlib/mathematics/geometry/tensors/product-restriction.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/product-restriction.el#L1)

构造两份局部限制核的乘积核、刻画其矩阵元与逐点积作用，并证明交换半环上张量限制对逐点张量积封闭。

## tensorKernelProduct {#api-1417f9af9e16d74818d0}

源码：`src/stdlib/mathematics/geometry/tensors/product-restriction.el:90` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/product-restriction.el#L90)

将两份局部核提升到成对指标空间并按因子串接，构造逐点张量积上的乘积核。

```el-signature
export fn tensorKernelProduct(S: Type(0), X: Type(0), U: Type(0), Y: Type(0), V: Type(0), K: Type(0), scalar: Semiring(K),
	sourceFirst: TensorLayout(S, X), sourceSecond: TensorLayout(S, U), targetFirst: TensorLayout(S, Y), targetSecond: TensorLayout(S, V),
	first: TensorKernel(S, X, Y, K, sourceFirst, targetFirst), second: TensorKernel(S, U, V, K, sourceSecond, targetSecond)):
```

### 示例：构造两份局部核的乘积核

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorKernel } from "el:mathematics/geometry/tensors/restriction.el"
import { tensorKernelProduct } from "el:mathematics/geometry/tensors/product-restriction.el"
fn demo(S: Type(0), X: Type(0), U: Type(0), Y: Type(0), V: Type(0), K: Type(0), scalar,
	sourceFirst: TensorLayout(S, X), sourceSecond: TensorLayout(S, U),
	targetFirst: TensorLayout(S, Y), targetSecond: TensorLayout(S, V),
	first: TensorKernel(S, X, Y, K, sourceFirst, targetFirst),
	second: TensorKernel(S, U, V, K, sourceSecond, targetSecond)) =>
	tensorKernelProduct(S, X, U, Y, V, K, scalar, sourceFirst, sourceSecond, targetFirst, targetSecond, first, second)
```

## tensorKernelProductEntry {#api-65a3efb0747437c56862}

源码：`src/stdlib/mathematics/geometry/tensors/product-restriction.el:112` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/product-restriction.el#L112)

乘积核在成对坐标处的矩阵元等于两份原核对应矩阵元之积。

```el-signature
export fn tensorKernelProductEntry(S: Type(0), X: Type(0), U: Type(0), Y: Type(0), V: Type(0), K: Type(0), scalar: Semiring(K),
	sourceFirst: TensorLayout(S, X), sourceSecond: TensorLayout(S, U), targetFirst: TensorLayout(S, Y), targetSecond: TensorLayout(S, V),
	first: TensorKernel(S, X, Y, K, sourceFirst, targetFirst), second: TensorKernel(S, U, V, K, sourceSecond, targetSecond),
	input: Pair(X, U), output: Pair(Y, V)):
```

### 示例：展开乘积核在成对坐标处的矩阵元

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorKernel } from "el:mathematics/geometry/tensors/restriction.el"
import { tensorKernelProductEntry } from "el:mathematics/geometry/tensors/product-restriction.el"
fn demo(S: Type(0), X: Type(0), U: Type(0), Y: Type(0), V: Type(0), K: Type(0), scalar,
	sourceFirst: TensorLayout(S, X), sourceSecond: TensorLayout(S, U),
	targetFirst: TensorLayout(S, Y), targetSecond: TensorLayout(S, V),
	first: TensorKernel(S, X, Y, K, sourceFirst, targetFirst),
	second: TensorKernel(S, U, V, K, sourceSecond, targetSecond), input, output) =>
	tensorKernelProductEntry(S, X, U, Y, V, K, scalar, sourceFirst, sourceSecond, targetFirst, targetSecond, first, second, input, output)
```

## tensorKernelProductApply {#api-f6510e84e3687c6e2c68}

源码：`src/stdlib/mathematics/geometry/tensors/product-restriction.el:158` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/product-restriction.el#L158)

交换半环上，乘积核作用于逐点张量积等于各自核作用结果的逐点乘积。

```el-signature
export fn tensorKernelProductApply(S: Type(0), X: Type(0), U: Type(0), Y: Type(0), V: Type(0), K: Type(0), scalar: Semiring(K),
	commute: fn(x: K, y: K): Eq(K, scalar.mul(x, y), scalar.mul(y, x)),
	sourceFirst: TensorLayout(S, X), sourceSecond: TensorLayout(S, U), targetFirst: TensorLayout(S, Y), targetSecond: TensorLayout(S, V),
	firstInputs: FiniteIndex(X), secondInputs: FiniteIndex(U), equalPair: fn(x: Pair(X, U), y: Pair(X, U)): Dec(Eq(Pair(X, U), x, y)),
	first: TensorKernel(S, X, Y, K, sourceFirst, targetFirst), second: TensorKernel(S, U, V, K, sourceSecond, targetSecond),
	a: X -> K, b: U -> K, output: Pair(Y, V)):
```

### 示例：将乘积核对逐点积的作用拆分为两份核作用的乘积

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorKernel } from "el:mathematics/geometry/tensors/restriction.el"
import { tensorKernelProductApply } from "el:mathematics/geometry/tensors/product-restriction.el"
fn demo(S: Type(0), X: Type(0), U: Type(0), Y: Type(0), V: Type(0), K: Type(0), scalar, commute,
	sourceFirst: TensorLayout(S, X), sourceSecond: TensorLayout(S, U),
	targetFirst: TensorLayout(S, Y), targetSecond: TensorLayout(S, V),
	firstInputs, secondInputs, equalPair,
	first: TensorKernel(S, X, Y, K, sourceFirst, targetFirst),
	second: TensorKernel(S, U, V, K, sourceSecond, targetSecond), a: X -> K, b: U -> K, output) =>
	tensorKernelProductApply(S, X, U, Y, V, K, scalar, commute, sourceFirst, sourceSecond, targetFirst, targetSecond, firstInputs, secondInputs, equalPair, first, second, a, b, output)
```

## tensorRestrictionProduct {#api-81eb1c76d631b55aa007}

源码：`src/stdlib/mathematics/geometry/tensors/product-restriction.el:216` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/product-restriction.el#L216)

交换半环上，两份张量限制的逐点张量积仍是张量限制。

```el-signature
export fn tensorRestrictionProduct(S: Type(0), X: Type(0), U: Type(0), Y: Type(0), V: Type(0), K: Type(0), scalar: Semiring(K),
	commute: fn(x: K, y: K): Eq(K, scalar.mul(x, y), scalar.mul(y, x)),
	sourceFirst: TensorLayout(S, X), sourceSecond: TensorLayout(S, U), targetFirst: TensorLayout(S, Y), targetSecond: TensorLayout(S, V),
	firstInputs: FiniteIndex(X), secondInputs: FiniteIndex(U), equalPair: fn(x: Pair(X, U), y: Pair(X, U)): Dec(Eq(Pair(X, U), x, y)),
	a: X -> K, b: U -> K, c: Y -> K, d: V -> K,
	left: IsTensorRestriction(S, X, Y, K, scalar, sourceFirst, targetFirst, firstInputs, a, c),
	right: IsTensorRestriction(S, U, V, K, scalar, sourceSecond, targetSecond, secondInputs, b, d)):
```

### 示例：合并两份张量限制得到逐点张量积的限制

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { IsTensorRestriction } from "el:mathematics/geometry/tensors/restriction.el"
import { tensorRestrictionProduct } from "el:mathematics/geometry/tensors/product-restriction.el"
fn demo(S: Type(0), X: Type(0), U: Type(0), Y: Type(0), V: Type(0), K: Type(0), scalar, commute,
	sourceFirst: TensorLayout(S, X), sourceSecond: TensorLayout(S, U),
	targetFirst: TensorLayout(S, Y), targetSecond: TensorLayout(S, V),
	firstInputs, secondInputs, equalPair, a: X -> K, b: U -> K, c: Y -> K, d: V -> K,
	left: IsTensorRestriction(S, X, Y, K, scalar, sourceFirst, targetFirst, firstInputs, a, c),
	right: IsTensorRestriction(S, U, V, K, scalar, sourceSecond, targetSecond, secondInputs, b, d)) =>
	tensorRestrictionProduct(S, X, U, Y, V, K, scalar, commute, sourceFirst, sourceSecond, targetFirst, targetSecond, firstInputs, secondInputs, equalPair, a, b, c, d, left, right)
```
