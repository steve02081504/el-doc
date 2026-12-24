# mathematics/geometry/tensors/wire-tree.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 伪度量上的共享标签连接树 {#api-2ac50284e9d91ac3f893}

源码：`src/stdlib/mathematics/geometry/tensors/wire-tree.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/wire-tree.el#L1)

在指定支持集诱导的完全图中求最小生成树，并按局部限制重放其共享标签构造。

## minimumTensorWireTree {#api-e6b18070ddf2bca0481f}

源码：`src/stdlib/mathematics/geometry/tensors/wire-tree.el:78` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/wire-tree.el#L78)

给定全站点伪距离矩阵及非空支持集，求诱导支持上的最小生成树，不加入其他站点。
Prim 算法以支持集首项为根，同代价时优先编号小的站点；边按逆添加顺序输出。

```el-signature
export fn minimumTensorWireTree(borrow distances: Tensor<element: Number>, support: Number[]): MinimumTensorWireTree
```

**返回类型**：[`MinimumTensorWireTree`](../../../../types.md#api-20298efcb78a3cdeec2e)

### 示例：求两个站点的连线代价

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { minimumTensorWireTree } from "el:mathematics/geometry/tensors/wire-tree.el"
let distances = Tensor<element: Number>(@[2, 2], @[0, 3, 3, 0])
let tree = minimumTensorWireTree(distances, @[0, 1])
let cost = tree.cost
```

## replayTensorWireTree {#api-ae29caaef556660604e4}

源码：`src/stdlib/mathematics/geometry/tensors/wire-tree.el:147` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/wire-tree.el#L147)

根据原伪距离矩阵重新核对树的每条边及总代价，按局部限制重放 D_support(q)，要求 q >= 1。
每一步比较压缩共享标签输入经局部映射得到的实际结果与扩展支持的目标张量。

```el-signature
export fn replayTensorWireTree(borrow distances: Tensor<element: Number>, borrow tree: MinimumTensorWireTree, labels: Number): Tensor<element: Number>
```

**返回类型**：[`Tensor`](../../../numerical-computing/tensor.md#api-7c7e7cebd20d307966e1)<element: [`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)>

### 示例：沿最小树传输两个标签

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { minimumTensorWireTree, replayTensorWireTree } from "el:mathematics/geometry/tensors/wire-tree.el"
let distances = Tensor<element: Number>(@[2, 2], @[0, 3, 3, 0])
let tree = minimumTensorWireTree(distances, @[0, 1])
let result = replayTensorWireTree(distances, tree, 2)
```
