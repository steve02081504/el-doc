# mathematics/geometry/tensors/diagonal-wires.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 对角连线拼接与三标签指示证明 {#api-e611c1d10f525e0c09f7}

源码：`src/stdlib/mathematics/geometry/tensors/diagonal-wires.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/diagonal-wires.el#L1)

构造两线经公共站点拼接为三站点共享标签的局部核，证明拼接限制以及三站点全等指示量刻画。

## TensorWireInput {#api-01e1b491356d56805c08}

源码：`src/stdlib/mathematics/geometry/tensors/diagonal-wires.el:31` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/diagonal-wires.el#L31)

两条待拼接共享标签线的输入指标类型：((a, b₁), (b₂, c))。

```el-signature
export fn TensorWireInput(X: Type(0)): Type(0)
```

**返回类型**：[`Type`](../../../language/proofs.md#api-2c69e2f6858e85964893)(0)

### 示例：构造双连线输入指标类型

```el
import { Type } from "el:language/proofs.el"
import { TensorWireInput } from "el:mathematics/geometry/tensors/diagonal-wires.el"
fn demo(X: Type(0)): Type(0) => TensorWireInput(X)
```

## TensorWireOutput {#api-0dd8ed956adf87f842ff}

源码：`src/stdlib/mathematics/geometry/tensors/diagonal-wires.el:40` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/diagonal-wires.el#L40)

三站点共享标签线的输出指标类型：(a, (b, c))。

```el-signature
export fn TensorWireOutput(X: Type(0)): Type(0)
```

**返回类型**：[`Type`](../../../language/proofs.md#api-2c69e2f6858e85964893)(0)

### 示例：构造三站点连线输出指标类型

```el
import { Type } from "el:language/proofs.el"
import { TensorWireOutput } from "el:mathematics/geometry/tensors/diagonal-wires.el"
fn demo(X: Type(0)): Type(0) => TensorWireOutput(X)
```

## tensorWirePairLayout {#api-9df14d7ae323b7e7c9fd}

源码：`src/stdlib/mathematics/geometry/tensors/diagonal-wires.el:51` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/diagonal-wires.el#L51)

两条连线分别落在 (a, b) 与 (b, c) 时的输入张量布局。

```el-signature
export fn tensorWirePairLayout(S: Type(0), X: Type(0), a: S, b: S, c: S): TensorLayout(S, TensorWireInput(X))
```

**返回类型**：[`TensorLayout`](layout.md#api-bab4de9b005ab34a7931)(`S`, `TensorWireInput`(`X`))

未解析：`S`、`TensorWireInput`、`X`

### 示例：构造双连线输入张量布局

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorWireInput, tensorWirePairLayout } from "el:mathematics/geometry/tensors/diagonal-wires.el"
fn demo(S: Type(0), X: Type(0), a: S, b: S, c: S): TensorLayout(S, TensorWireInput(X)) =>
	tensorWirePairLayout(S, X, a, b, c)
```

## tensorWireTripleLayout {#api-6deef867052d1625f9be}

源码：`src/stdlib/mathematics/geometry/tensors/diagonal-wires.el:65` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/diagonal-wires.el#L65)

三站点共享标签落在 (a, (b, c)) 时的输出张量布局。

```el-signature
export fn tensorWireTripleLayout(S: Type(0), X: Type(0), a: S, b: S, c: S): TensorLayout(S, TensorWireOutput(X))
```

**返回类型**：[`TensorLayout`](layout.md#api-bab4de9b005ab34a7931)(`S`, `TensorWireOutput`(`X`))

未解析：`S`、`TensorWireOutput`、`X`

### 示例：构造三站点连线输出张量布局

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorWireOutput, tensorWireTripleLayout } from "el:mathematics/geometry/tensors/diagonal-wires.el"
fn demo(S: Type(0), X: Type(0), a: S, b: S, c: S): TensorLayout(S, TensorWireOutput(X)) =>
	tensorWireTripleLayout(S, X, a, b, c)
```

## tensorWirePair {#api-28b973237897f9cb2c0d}

源码：`src/stdlib/mathematics/geometry/tensors/diagonal-wires.el:78` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/diagonal-wires.el#L78)

两条独立等值线的逐点乘积张量。

```el-signature
export fn tensorWirePair(X: Type(0), K: Type(0), scalar: Semiring(K), equal: fn(x: X, y: X): Dec(Eq(X, x, y))): TensorWireInput(X) -> K
```

**返回类型**：`TensorWireInput`(`X`) -> `K`

未解析：`TensorWireInput`、`X`、`K`

### 示例：构造双等值线乘积张量

```el
import { Type, Eq } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { TensorWireInput, tensorWirePair } from "el:mathematics/geometry/tensors/diagonal-wires.el"
fn demo(X: Type(0), K: Type(0), scalar, equal: fn(x: X, y: X): Dec(Eq(X, x, y))): TensorWireInput(X) -> K =>
	tensorWirePair(X, K, scalar, equal)
```

## tensorWireTriple {#api-05910af5ec5674f71dc0}

源码：`src/stdlib/mathematics/geometry/tensors/diagonal-wires.el:91` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/diagonal-wires.el#L91)

三站点共享等值线张量，由相邻两对站点相等指示量相乘构成。

```el-signature
export fn tensorWireTriple(X: Type(0), K: Type(0), scalar: Semiring(K), equal: fn(x: X, y: X): Dec(Eq(X, x, y))): TensorWireOutput(X) -> K
```

**返回类型**：`TensorWireOutput`(`X`) -> `K`

未解析：`TensorWireOutput`、`X`、`K`

### 示例：构造三站点共享等值线张量

```el
import { Type, Eq } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { TensorWireOutput, tensorWireTriple } from "el:mathematics/geometry/tensors/diagonal-wires.el"
fn demo(X: Type(0), K: Type(0), scalar, equal: fn(x: X, y: X): Dec(Eq(X, x, y))): TensorWireOutput(X) -> K =>
	tensorWireTriple(X, K, scalar, equal)
```

## tensorWireJoinKernel {#api-6680790b37d4b01758e1}

源码：`src/stdlib/mathematics/geometry/tensors/diagonal-wires.el:121` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/diagonal-wires.el#L121)

构造在公共站点 b 合并两条共享线的局部因子核。

```el-signature
export fn tensorWireJoinKernel(S: Type(0), X: Type(0), K: Type(0), scalar: Semiring(K),
	equal: fn(x: X, y: X): Dec(Eq(X, x, y)), a: S, b: S, c: S):
```

### 示例：构造在公共站点拼接两线的局部核

```el
import { Type, Eq } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { tensorWireJoinKernel } from "el:mathematics/geometry/tensors/diagonal-wires.el"
fn demo(S: Type(0), X: Type(0), K: Type(0), scalar, equal: fn(x: X, y: X): Dec(Eq(X, x, y)), a: S, b: S, c: S) =>
	tensorWireJoinKernel(S, X, K, scalar, equal, a, b, c)
```

## tensorWireJoinEntry {#api-56c83f019508244d1d6b}

源码：`src/stdlib/mathematics/geometry/tensors/diagonal-wires.el:158` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/diagonal-wires.el#L158)

拼接核在给定输入输出坐标处的显式四因子乘积系数。

```el-signature
export fn tensorWireJoinEntry(X: Type(0), K: Type(0), scalar: Semiring(K), equal: fn(x: X, y: X): Dec(Eq(X, x, y)),
	input: TensorWireInput(X), output: TensorWireOutput(X)): K
```

**返回类型**：[`K`](../../../../types.md#api-3d5b9ffdc9b3be5fe9f8)

### 示例：计算拼接核在指定坐标处的系数

```el
import { Type, Eq } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { TensorWireInput, TensorWireOutput, tensorWireJoinEntry } from "el:mathematics/geometry/tensors/diagonal-wires.el"
fn demo(X: Type(0), K: Type(0), scalar, equal: fn(x: X, y: X): Dec(Eq(X, x, y)),
	input: TensorWireInput(X), output: TensorWireOutput(X)): K =>
	tensorWireJoinEntry(X, K, scalar, equal, input, output)
```

## tensorWireJoinKernelEntry {#api-39adee82fadea610a4e7}

源码：`src/stdlib/mathematics/geometry/tensors/diagonal-wires.el:176` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/diagonal-wires.el#L176)

拼接核展开得到的矩阵元等于 tensorWireJoinEntry。

```el-signature
export fn tensorWireJoinKernelEntry(S: Type(0), X: Type(0), K: Type(0), scalar: Semiring(K),
	equal: fn(x: X, y: X): Dec(Eq(X, x, y)), a: S, b: S, c: S, input: TensorWireInput(X), output: TensorWireOutput(X)):
```

### 示例：证明拼接核矩阵元与显式公式一致

```el
import { Type, Eq } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { TensorWireInput, TensorWireOutput, tensorWireJoinKernelEntry } from "el:mathematics/geometry/tensors/diagonal-wires.el"
fn demo(S: Type(0), X: Type(0), K: Type(0), scalar, equal: fn(x: X, y: X): Dec(Eq(X, x, y)),
	a: S, b: S, c: S, input: TensorWireInput(X), output: TensorWireOutput(X)) =>
	tensorWireJoinKernelEntry(S, X, K, scalar, equal, a, b, c, input, output)
```

## tensorWireJoinInput {#api-1f4bb3c36c2e46c0b0b0}

源码：`src/stdlib/mathematics/geometry/tensors/diagonal-wires.el:196` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/diagonal-wires.el#L196)

将三站点输出坐标复制中间标签后嵌入为唯一匹配的四分量输入坐标。

```el-signature
export fn tensorWireJoinInput(X: Type(0), output: TensorWireOutput(X)): TensorWireInput(X)
```

**返回类型**：`TensorWireInput`(`X`)

未解析：`TensorWireInput`、`X`

### 示例：由三站点输出坐标生成唯一匹配输入坐标

```el
import { Type } from "el:language/proofs.el"
import { TensorWireInput, TensorWireOutput, tensorWireJoinInput } from "el:mathematics/geometry/tensors/diagonal-wires.el"
fn demo(X: Type(0), output: TensorWireOutput(X)): TensorWireInput(X) =>
	tensorWireJoinInput(X, output)
```

## tensorWireJoinEntryAt {#api-4cecfbb2661835dc5215}

源码：`src/stdlib/mathematics/geometry/tensors/diagonal-wires.el:208` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/diagonal-wires.el#L208)

拼接系数在唯一匹配输入 tensorWireJoinInput(output) 处等于半环一。

```el-signature
export fn tensorWireJoinEntryAt(X: Type(0), K: Type(0), scalar: Semiring(K), equal: fn(x: X, y: X): Dec(Eq(X, x, y)), output: TensorWireOutput(X)):
```

### 示例：证明拼接系数在匹配坐标处为一

```el
import { Type, Eq } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { TensorWireOutput, tensorWireJoinEntryAt } from "el:mathematics/geometry/tensors/diagonal-wires.el"
fn demo(X: Type(0), K: Type(0), scalar, equal: fn(x: X, y: X): Dec(Eq(X, x, y)), output: TensorWireOutput(X)) =>
	tensorWireJoinEntryAt(X, K, scalar, equal, output)
```

## tensorWireJoinEntryAway {#api-d155c51236a11eddd5c2}

源码：`src/stdlib/mathematics/geometry/tensors/diagonal-wires.el:234` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/diagonal-wires.el#L234)

拼接系数在任意非匹配输入处等于半环零。

```el-signature
export fn tensorWireJoinEntryAway(X: Type(0), K: Type(0), scalar: Semiring(K), equal: fn(x: X, y: X): Dec(Eq(X, x, y)),
	input: TensorWireInput(X), output: TensorWireOutput(X), different: Not(Eq(TensorWireInput(X), input, tensorWireJoinInput(X, output)))):
```

### 示例：证明拼接系数在非匹配坐标处为零

```el
import { Type, Eq } from "el:language/proofs.el"
import { Dec, Not } from "el:mathematics/proof/propositions.el"
import { TensorWireInput, TensorWireOutput, tensorWireJoinInput, tensorWireJoinEntryAway } from "el:mathematics/geometry/tensors/diagonal-wires.el"
fn demo(X: Type(0), K: Type(0), scalar, equal: fn(x: X, y: X): Dec(Eq(X, x, y)),
	input: TensorWireInput(X), output: TensorWireOutput(X),
	different: Not(Eq(TensorWireInput(X), input, tensorWireJoinInput(X, output)))) =>
	tensorWireJoinEntryAway(X, K, scalar, equal, input, output, different)
```

## tensorWireJoinApply {#api-1fbb4ba23546d8a5e918}

源码：`src/stdlib/mathematics/geometry/tensors/diagonal-wires.el:296` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/diagonal-wires.el#L296)

拼接核作用在任意输入张量上逐点抽出对应匹配坐标处的值。

```el-signature
export fn tensorWireJoinApply(S: Type(0), X: Type(0), K: Type(0), scalar: Semiring(K),
	equal: fn(x: X, y: X): Dec(Eq(X, x, y)), a: S, b: S, c: S, inputs: FiniteIndex(TensorWireInput(X)), tensor: TensorWireInput(X) -> K,
	output: TensorWireOutput(X)):
```

### 示例：证明拼接核收缩逐点抽出匹配坐标值

```el
import { Type, Eq } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { TensorWireInput, TensorWireOutput, tensorWireJoinApply } from "el:mathematics/geometry/tensors/diagonal-wires.el"
fn demo(S: Type(0), X: Type(0), K: Type(0), scalar, equal: fn(x: X, y: X): Dec(Eq(X, x, y)),
	a: S, b: S, c: S, inputs, tensor: TensorWireInput(X) -> K, output: TensorWireOutput(X)) =>
	tensorWireJoinApply(S, X, K, scalar, equal, a, b, c, inputs, tensor, output)
```

## tensorWireJoinRestriction {#api-4d8aeff8d355b5020688}

源码：`src/stdlib/mathematics/geometry/tensors/diagonal-wires.el:339` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/diagonal-wires.el#L339)

两条共端点等值线的逐点乘积可通过局部线性限制拼接为三站点等值线。

```el-signature
export fn tensorWireJoinRestriction(S: Type(0), X: Type(0), K: Type(0), scalar: Semiring(K),
	equal: fn(x: X, y: X): Dec(Eq(X, x, y)), a: S, b: S, c: S, inputs: FiniteIndex(TensorWireInput(X))):
```

### 示例：证明两线拼接为三站点等值线的张量限制

```el
import { Type, Eq } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { tensorWireJoinRestriction } from "el:mathematics/geometry/tensors/diagonal-wires.el"
fn demo(S: Type(0), X: Type(0), K: Type(0), scalar, equal: fn(x: X, y: X): Dec(Eq(X, x, y)),
	a: S, b: S, c: S, inputs) =>
	tensorWireJoinRestriction(S, X, K, scalar, equal, a, b, c, inputs)
```

## tensorWireTripleIndicator {#api-006ff705701ff9897351}

源码：`src/stdlib/mathematics/geometry/tensors/diagonal-wires.el:367` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/diagonal-wires.el#L367)

三站点共享等值线张量逐点等于三个标签全部相等的指示量。

```el-signature
export fn tensorWireTripleIndicator(X: Type(0), K: Type(0), scalar: Semiring(K), equal: fn(x: X, y: X): Dec(Eq(X, x, y)),
	output: TensorWireOutput(X)):
```

### 示例：证明三站点等值线张量等于全等指示量

```el
import { Type, Eq } from "el:language/proofs.el"
import { Dec } from "el:mathematics/proof/propositions.el"
import { TensorWireOutput, tensorWireTripleIndicator } from "el:mathematics/geometry/tensors/diagonal-wires.el"
fn demo(X: Type(0), K: Type(0), scalar, equal: fn(x: X, y: X): Dec(Eq(X, x, y)), output: TensorWireOutput(X)) =>
	tensorWireTripleIndicator(X, K, scalar, equal, output)
```
