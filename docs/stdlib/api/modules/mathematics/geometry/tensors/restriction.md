# mathematics/geometry/tensors/restriction.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 局部线性核与张量限制 {#api-e44a9896a3334e3f2482}

源码：`src/stdlib/mathematics/geometry/tensors/restriction.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/restriction.el#L1)

定义局部限制核 TensorKernel、核矩阵展开与有限收缩作用、限制命题 IsTensorRestriction，以及枚举无关性、复合求值与站点重分组。

## TensorKernel {#api-68c9b5862268142c58c8}

源码：`src/stdlib/mathematics/geometry/tensors/restriction.el:28` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/restriction.el#L28)

定义在旧指标与新指标配对布局上的局部因子核。

```el-signature
export fn TensorKernel(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), source: TensorLayout(S, X), target: TensorLayout(S, Y)): Type(0)
```

**返回类型**：[`Type`](../../../language/proofs.md#api-2c69e2f6858e85964893)(0)

### 示例：声明配对布局上的局部因子核参数

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorKernel } from "el:mathematics/geometry/tensors/restriction.el"
fn keep(S: Type(0), X: Type(0), Y: Type(0), K: Type(0),
	source: TensorLayout(S, X), target: TensorLayout(S, Y),
	kernel: TensorKernel(S, X, Y, K, source, target)): TensorKernel(S, X, Y, K, source, target) => kernel
```

## tensorKernelMatrix {#api-19c7010d938f651841c7}

源码：`src/stdlib/mathematics/geometry/tensors/restriction.el:42` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/restriction.el#L42)

将局部因子核展开为以新指标为行、旧指标为列的系数矩阵。

```el-signature
export fn tensorKernelMatrix(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), kernel: TensorKernel(S, X, Y, K, source, target)): IndexedMatrix(Y, X, K)
```

**返回类型**：`IndexedMatrix`(`Y`, `X`, `K`)

未解析：`IndexedMatrix`、`Y`、`X`、`K`

### 示例：将局部因子核展开为系数矩阵

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorKernel, tensorKernelMatrix } from "el:mathematics/geometry/tensors/restriction.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), target: TensorLayout(S, Y),
	kernel: TensorKernel(S, X, Y, K, source, target)) =>
	tensorKernelMatrix(S, X, Y, K, scalar, source, target, kernel)
```

## tensorKernelApply {#api-aa3aa3dd986d6d933055}

源码：`src/stdlib/mathematics/geometry/tensors/restriction.el:58` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/restriction.el#L58)

对输入指标有限枚举执行局部核矩阵收缩，得到目标布局上的输出张量。

```el-signature
export fn tensorKernelApply(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), inputs: FiniteIndex(X),
	kernel: TensorKernel(S, X, Y, K, source, target), tensor: X -> K): Y -> K
```

**返回类型**：`Y` -> `K`

未解析：`Y`、`K`

### 示例：用局部因子核对输入张量执行有限收缩

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorKernel, tensorKernelApply } from "el:mathematics/geometry/tensors/restriction.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), target: TensorLayout(S, Y), inputs,
	kernel: TensorKernel(S, X, Y, K, source, target), tensor: X -> K): Y -> K =>
	tensorKernelApply(S, X, Y, K, scalar, source, target, inputs, kernel, tensor)
```

## IsTensorRestriction {#api-bbb82d17566017d6c371}

源码：`src/stdlib/mathematics/geometry/tensors/restriction.el:76` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/restriction.el#L76)

断言存在局部因子核使得输出张量等于该核对输入张量的有限收缩。

```el-signature
export fn IsTensorRestriction(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), inputs: FiniteIndex(X), tensor: X -> K, output: Y -> K): Prop
```

**返回类型**：[`Prop`](../../../language/proofs.md#api-a376131941dc82f3eb3f)

### 示例：声明两个张量之间存在局部线性限制关系

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { IsTensorRestriction } from "el:mathematics/geometry/tensors/restriction.el"
fn keep(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), target: TensorLayout(S, Y), inputs,
	tensor: X -> K, output: Y -> K,
	witness: IsTensorRestriction(S, X, Y, K, scalar, source, target, inputs, tensor, output)):
	IsTensorRestriction(S, X, Y, K, scalar, source, target, inputs, tensor, output) => witness
```

## tensorKernelRestriction {#api-bdd047afcb8ae92a203a}

源码：`src/stdlib/mathematics/geometry/tensors/restriction.el:92` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/restriction.el#L92)

任意具体局部核作用于输入张量得到的结果都自然构成张量限制。

```el-signature
export fn tensorKernelRestriction(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), inputs: FiniteIndex(X),
	kernel: TensorKernel(S, X, Y, K, source, target), tensor: X -> K):
```

### 示例：由具体局部核收缩直接构造张量限制证据

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorKernel, tensorKernelRestriction } from "el:mathematics/geometry/tensors/restriction.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), target: TensorLayout(S, Y), inputs,
	kernel: TensorKernel(S, X, Y, K, source, target), tensor: X -> K) =>
	tensorKernelRestriction(S, X, Y, K, scalar, source, target, inputs, kernel, tensor)
```

## tensorRestrictionEnumeration {#api-9d7834e4d590f95688cf}

源码：`src/stdlib/mathematics/geometry/tensors/restriction.el:112` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/restriction.el#L112)

替换输入指标的有限枚举不改变张量限制命题是否成立。

```el-signature
export fn tensorRestrictionEnumeration(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), first: FiniteIndex(X), second: FiniteIndex(X), tensor: X -> K, output: Y -> K,
	witness: IsTensorRestriction(S, X, Y, K, scalar, source, target, first, tensor, output)):
```

### 示例：替换输入指标的有限枚举并保持限制关系

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { IsTensorRestriction, tensorRestrictionEnumeration } from "el:mathematics/geometry/tensors/restriction.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), target: TensorLayout(S, Y), first, second,
	tensor: X -> K, output: Y -> K,
	witness: IsTensorRestriction(S, X, Y, K, scalar, source, target, first, tensor, output)) =>
	tensorRestrictionEnumeration(S, X, Y, K, scalar, source, target, first, second, tensor, output, witness)
```

## tensorKernelComposeApply {#api-dfe9e7f49ca20c819908}

源码：`src/stdlib/mathematics/geometry/tensors/restriction.el:139` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/restriction.el#L139)

连续两次局部核收缩等于将两核矩阵先相乘再作用于输入张量。

```el-signature
export fn tensorKernelComposeApply(S: Type(0), X: Type(0), Y: Type(0), Z: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), middle: TensorLayout(S, Y), target: TensorLayout(S, Z), inputs: FiniteIndex(X), intermediate: FiniteIndex(Y),
	first: TensorKernel(S, X, Y, K, source, middle), second: TensorKernel(S, Y, Z, K, middle, target), tensor: X -> K):
```

### 示例：将连续两次局部核收缩等价为复合矩阵一次作用

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { TensorKernel, tensorKernelComposeApply } from "el:mathematics/geometry/tensors/restriction.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), Z: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), middle: TensorLayout(S, Y), target: TensorLayout(S, Z),
	inputs, intermediate,
	first: TensorKernel(S, X, Y, K, source, middle),
	second: TensorKernel(S, Y, Z, K, middle, target), tensor: X -> K) =>
	tensorKernelComposeApply(S, X, Y, Z, K, scalar, source, middle, target, inputs, intermediate, first, second, tensor)
```

## tensorRestrictionRegroup {#api-7c23805359ccedba7e84}

源码：`src/stdlib/mathematics/geometry/tensors/restriction.el:166` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/restriction.el#L166)

沿任意多对一站点映射重分组后，原有张量限制关系保持成立。

```el-signature
export fn tensorRestrictionRegroup(S: Type(0), T: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	source: TensorLayout(S, X), target: TensorLayout(S, Y), move: S -> T, inputs: FiniteIndex(X), tensor: X -> K, output: Y -> K,
	witness: IsTensorRestriction(S, X, Y, K, scalar, source, target, inputs, tensor, output)):
```

### 示例：沿多对一站点映射重分组后保持张量限制

```el
import { Type } from "el:language/proofs.el"
import { TensorLayout } from "el:mathematics/geometry/tensors/layout.el"
import { IsTensorRestriction, tensorRestrictionRegroup } from "el:mathematics/geometry/tensors/restriction.el"
fn demo(S: Type(0), T: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar,
	source: TensorLayout(S, X), target: TensorLayout(S, Y), move: S -> T, inputs,
	tensor: X -> K, output: Y -> K,
	witness: IsTensorRestriction(S, X, Y, K, scalar, source, target, inputs, tensor, output)) =>
	tensorRestrictionRegroup(S, T, X, Y, K, scalar, source, target, move, inputs, tensor, output, witness)
```
