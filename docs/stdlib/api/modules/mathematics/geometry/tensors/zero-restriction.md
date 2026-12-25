# mathematics/geometry/tensors/zero-restriction.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 零张量限制与零输入保持 {#api-ce5ef903bec2f07ebfb5}

源码：`src/stdlib/mathematics/geometry/tensors/zero-restriction.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/zero-restriction.el#L1)

证明任意张量均可限制到零张量，且零张量在任意局部线性限制下的输出仍逐点为零。

## tensorZeroRestriction {#api-4a994860df27e2966649}

源码：`src/stdlib/mathematics/geometry/tensors/zero-restriction.el:30` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/zero-restriction.el#L30)

构造常值零核，证明任意张量都能局部线性限制到目标布局上的零张量。

```el-signature
export fn tensorZeroRestriction(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), inputs: FiniteIndex(X), input: X -> K):
```

### 示例：证明任意张量都能限制到目标布局上的零张量

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { tensorZeroRestriction } from "el:mathematics/geometry/tensors/zero-restriction.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), target: TensorLayout(S, Y), inputs, input: X -> K) =>
	tensorZeroRestriction(S, X, Y, K, scalar, source, target, inputs, input)
```

## tensorRestrictionVanishes {#api-2d1d369f4cbcd289fa11}

源码：`src/stdlib/mathematics/geometry/tensors/zero-restriction.el:59` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/zero-restriction.el#L59)

若输入张量逐点为零，则其任意局部线性限制输出也逐点为零。

```el-signature
export fn tensorRestrictionVanishes(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), inputs: FiniteIndex(X), input: X -> K, output: Y -> K,
	witness: IsTensorRestriction(S, X, Y, K, scalar, source, target, inputs, input, output),
	vanishes: fn(x: X): Eq(K, input(x), scalar.zero), y: Y): Eq(K, output(y), scalar.zero)
```

**返回类型**：[`Eq`](../../../language/proofs.md#api-d323fe4b5742a94294fc)(`K`, `output`(`y`), `scalar`.`zero`)

未解析：`K`、`output`、`y`、`scalar`、`zero`

### 示例：由零输入张量推出其局部线性限制输出逐点为零

```el
import { Type, Eq } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { IsTensorRestriction } from "el:mathematics/geometry/tensors/restriction.el"
import { tensorRestrictionVanishes } from "el:mathematics/geometry/tensors/zero-restriction.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), target: TensorLayout(S, Y), inputs,
	input: X -> K, output: Y -> K,
	witness: IsTensorRestriction(S, X, Y, K, scalar, source, target, inputs, input, output),
	vanishes: fn(x: X): Eq(K, input(x), scalar.zero), y: Y): Eq(K, output(y), scalar.zero) =>
	tensorRestrictionVanishes(S, X, Y, K, scalar, source, target, inputs, input, output, witness, vanishes, y)
```
