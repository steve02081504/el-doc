# mathematics/geometry/tensors/pure-restriction.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 张量限制的纯系数刻画 {#api-16155d845fdac7a658f0}

源码：`src/stdlib/mathematics/geometry/tensors/pure-restriction.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/pure-restriction.el#L1)

证明局部因子核形式的张量限制等价于存在纯系数函数及其对应的有限矩阵收缩。

## tensorCoefficientMatrix {#api-a8086bd59468773d230d}

源码：`src/stdlib/mathematics/geometry/tensors/pure-restriction.el:27` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/pure-restriction.el#L27)

将配对指标上的系数函数改写为以新指标为行、旧指标为列的矩阵。

```el-signature
export fn tensorCoefficientMatrix(X: Type(0), Y: Type(0), K: Type(0), coefficient: Pair(X, Y) -> K): IndexedMatrix(Y, X, K)
```

**返回类型**：`IndexedMatrix`(`Y`, `X`, `K`)

未解析：`IndexedMatrix`、`Y`、`X`、`K`

### 示例：将配对系数函数改写为系数矩阵

```el
import { Type } from "el:language/proofs.el"
import { tensorCoefficientMatrix } from "el:mathematics/geometry/tensors/pure-restriction.el"
fn demo(X: Type(0), Y: Type(0), K: Type(0), coefficient) =>
	tensorCoefficientMatrix(X, Y, K, coefficient)
```

## tensorRestrictionIffPure {#api-9f0d7f569c0c84be5077}

源码：`src/stdlib/mathematics/geometry/tensors/pure-restriction.el:42` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/pure-restriction.el#L42)

存在局部核收缩等价于存在满足同样收缩等式的纯系数函数。

```el-signature
export fn tensorRestrictionIffPure(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), inputs: FiniteIndex(X), tensor: X -> K, output: Y -> K):
```

### 示例：在局部核限制与纯系数收缩之间互相转换

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { tensorRestrictionIffPure } from "el:mathematics/geometry/tensors/pure-restriction.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), target: TensorLayout(S, Y), inputs, tensor: X -> K, output: Y -> K) =>
	tensorRestrictionIffPure(S, X, Y, K, scalar, source, target, inputs, tensor, output)
```
