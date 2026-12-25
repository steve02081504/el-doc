# mathematics/geometry/tensors/atomic-kernel.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 单站点原子限制核 {#api-5b30b6aac71645f89b1f}

源码：`src/stdlib/mathematics/geometry/tensors/atomic-kernel.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/atomic-kernel.el#L1)

证明当输入与输出指标落在同一原子站点时，任意系数矩阵都可表示为单因子局部核并给出张量限制。

## tensorAtomicKernel {#api-13be39ff68a6cc8ce503}

源码：`src/stdlib/mathematics/geometry/tensors/atomic-kernel.el:27` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/atomic-kernel.el#L27)

将同一原子站点上的任意系数矩阵包装为单因子局部核。

```el-signature
export fn tensorAtomicKernel(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	owner: S, matrix: IndexedMatrix(Y, X, K)):
```

### 示例：将同站点矩阵包装为单因子局部核

```el
import { Type } from "el:language/proofs.el"
import { tensorAtomicKernel } from "el:mathematics/geometry/tensors/atomic-kernel.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar, owner: S, matrix) =>
	tensorAtomicKernel(S, X, Y, K, scalar, owner, matrix)
```

## tensorAtomicKernelMatrix {#api-afda6e7e1e8327ec2391}

源码：`src/stdlib/mathematics/geometry/tensors/atomic-kernel.el:48` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/atomic-kernel.el#L48)

原子局部核展开得到的系数矩阵等于原矩阵。

```el-signature
export fn tensorAtomicKernelMatrix(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	owner: S, matrix: IndexedMatrix(Y, X, K)):
```

### 示例：证明原子局部核展开后还原为原矩阵

```el
import { Type } from "el:language/proofs.el"
import { tensorAtomicKernelMatrix } from "el:mathematics/geometry/tensors/atomic-kernel.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar, owner: S, matrix) =>
	tensorAtomicKernelMatrix(S, X, Y, K, scalar, owner, matrix)
```

## tensorAtomicRestriction {#api-bd95a258c1b56346ecf4}

源码：`src/stdlib/mathematics/geometry/tensors/atomic-kernel.el:65` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/atomic-kernel.el#L65)

同站点的任意矩阵作用都是合法的张量限制。

```el-signature
export fn tensorAtomicRestriction(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar: Semiring(K),
	owner: S, inputs: FiniteIndex(X), matrix: IndexedMatrix(Y, X, K), tensor: X -> K):
```

### 示例：证明同站点矩阵作用构成张量限制

```el
import { Type } from "el:language/proofs.el"
import { tensorAtomicRestriction } from "el:mathematics/geometry/tensors/atomic-kernel.el"
fn demo(S: Type(0), X: Type(0), Y: Type(0), K: Type(0), scalar, owner: S, inputs, matrix, tensor: X -> K) =>
	tensorAtomicRestriction(S, X, Y, K, scalar, owner, inputs, matrix, tensor)
```
