# mathematics/geometry/tensors/restriction-action.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 输出拉回与纯权重左乘闭包 {#api-fa5c6871ed0fce38540f}

源码：`src/stdlib/mathematics/geometry/tensors/restriction-action.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/restriction-action.el#L1)

证明张量限制在输出端局部代换、纯输出权重左乘以及二者复合下保持封闭。

## tensorRestrictionPull {#api-e27202b75b17e80ae1a0}

源码：`src/stdlib/mathematics/geometry/tensors/restriction-action.el:36` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/restriction-action.el#L36)

对张量限制的输出端施加局部指标拉回，所得仍是张量限制。

```el-signature
export fn tensorRestrictionPull(S: Type(0), X: Type(0), Y: Type(0), Z: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), middle: TensorLayout(S, Y), target: TensorLayout(S, Z), inputs: FiniteIndex(X),
	input: X -> K, output: Y -> K, pull: Z -> Y, local: TensorLocal(S, Z, Y, target, middle, pull),
	witness: IsTensorRestriction(S, X, Y, K, scalar, source, middle, inputs, input, output)):
```

### 示例：对限制输出施加局部指标拉回

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorLocal } from "el:mathematics/geometry/tensors/locality.el"
import { IsTensorRestriction } from "el:mathematics/geometry/tensors/restriction.el"
import { tensorRestrictionPull } from "el:mathematics/geometry/tensors/restriction-action.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), Z: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), middle: TensorLayout(S, Y), target: TensorLayout(S, Z),
	inputs, input: X -> K, output: Y -> K, pull: Z -> Y,
	local: TensorLocal(S, Z, Y, target, middle, pull),
	witness: IsTensorRestriction(S, X, Y, K, scalar, source, middle, inputs, input, output)) =>
	tensorRestrictionPull(S, X, Y, Z, K, scalar, source, middle, target, inputs, input, output, pull, local, witness)
```

## tensorRestrictionMultiplyLeft {#api-79095c2bc6426190d72c}

源码：`src/stdlib/mathematics/geometry/tensors/restriction-action.el:90` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/restriction-action.el#L90)

用纯输出张量从左侧逐点乘以限制输出，所得仍是张量限制。

```el-signature
export fn tensorRestrictionMultiplyLeft(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), inputs: FiniteIndex(X),
	input: X -> K, output: Y -> K, weight: Y -> K,
	witness: IsTensorRestriction(S, X, Y, K, scalar, source, target, inputs, input, output),
	pure: IsTensorPure(S, Y, K, scalar, target, weight)):
```

### 示例：用纯权重从左侧逐点乘以限制输出

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { IsTensorPure } from "el:mathematics/geometry/tensors/pure.el"
import { IsTensorRestriction } from "el:mathematics/geometry/tensors/restriction.el"
import { tensorRestrictionMultiplyLeft } from "el:mathematics/geometry/tensors/restriction-action.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), target: TensorLayout(S, Y), inputs,
	input: X -> K, output: Y -> K, weight: Y -> K,
	witness: IsTensorRestriction(S, X, Y, K, scalar, source, target, inputs, input, output),
	pure: IsTensorPure(S, Y, K, scalar, target, weight)) =>
	tensorRestrictionMultiplyLeft(S, X, Y, K, scalar, source, target, inputs, input, output, weight, witness, pure)
```

## tensorRestrictionPullMultiplyLeft {#api-e468b8520244d8ef7eb0}

源码：`src/stdlib/mathematics/geometry/tensors/restriction-action.el:167` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/restriction-action.el#L167)

先对限制输出做局部拉回再左乘纯权重，所得仍是张量限制。

```el-signature
export fn tensorRestrictionPullMultiplyLeft(S: Type(0), X: Type(0), Y: Type(0), Z: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), middle: TensorLayout(S, Y), target: TensorLayout(S, Z), inputs: FiniteIndex(X),
	input: X -> K, output: Y -> K, pull: Z -> Y, local: TensorLocal(S, Z, Y, target, middle, pull), weight: Z -> K,
	witness: IsTensorRestriction(S, X, Y, K, scalar, source, middle, inputs, input, output),
	pure: IsTensorPure(S, Z, K, scalar, target, weight)):
```

### 示例：复合输出拉回与纯权重左乘操作

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorLocal } from "el:mathematics/geometry/tensors/locality.el"
import { IsTensorPure } from "el:mathematics/geometry/tensors/pure.el"
import { IsTensorRestriction } from "el:mathematics/geometry/tensors/restriction.el"
import { tensorRestrictionPullMultiplyLeft } from "el:mathematics/geometry/tensors/restriction-action.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), Z: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), middle: TensorLayout(S, Y), target: TensorLayout(S, Z),
	inputs, input: X -> K, output: Y -> K, pull: Z -> Y,
	local: TensorLocal(S, Z, Y, target, middle, pull), weight: Z -> K,
	witness: IsTensorRestriction(S, X, Y, K, scalar, source, middle, inputs, input, output),
	pure: IsTensorPure(S, Z, K, scalar, target, weight)) =>
	tensorRestrictionPullMultiplyLeft(S, X, Y, Z, K, scalar, source, middle, target, inputs, input, output, pull, local, weight, witness, pure)
```
