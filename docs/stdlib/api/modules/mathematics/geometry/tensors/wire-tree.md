# mathematics/geometry/tensors/wire-tree.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 伪度量上的共享标签连接树 {#api-2ac50284e9d91ac3f893}

源码：`src/stdlib/mathematics/geometry/tensors/wire-tree.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/wire-tree.el#L1)

在指定支持集诱导的完全图中求最小生成树，并按局部限制重放其共享标签构造。

## TensorWireEdge {#api-b3e08fba8fdcd598d283}

源码：`src/stdlib/mathematics/geometry/tensors/wire-tree.el:19` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/wire-tree.el#L19)

共享标签连接树中的一条有向边，记录父站点、子站点与对应的伪距离代价。

```el-signature
export @assign(mode: "copy") class TensorWireEdge
```

### 示例：构造连接两个站点的有向带权边

```el
import { TensorWireEdge } from "el:mathematics/geometry/tensors/wire-tree.el"
let edge = TensorWireEdge(0, 1, 3)
```

## MinimumTensorWireTree {#api-20298efcb78a3cdeec2e}

源码：`src/stdlib/mathematics/geometry/tensors/wire-tree.el:37` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/wire-tree.el#L37)

伪度量支持集上的最小生成树，保存站点数、支持集、根节点、逆添加序边表与总代价。

```el-signature
export @assign(mode: "copy") class MinimumTensorWireTree
```

### 示例：构造两站点最小生成树记录

```el
import { MinimumTensorWireTree, TensorWireEdge } from "el:mathematics/geometry/tensors/wire-tree.el"
let tree = MinimumTensorWireTree(2, @[0, 1], 0, @[TensorWireEdge(0, 1, 3)], 3)
```

## minimumTensorWireTree {#api-e6b18070ddf2bca0481f}

源码：`src/stdlib/mathematics/geometry/tensors/wire-tree.el:90` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/wire-tree.el#L90)

给定全站点伪距离矩阵及非空支持集，求诱导支持上的最小生成树，不加入其他站点。
Prim 算法以支持集首项为根，同代价时优先编号小的站点；边按逆添加顺序输出。

```el-signature
export fn minimumTensorWireTree(borrow distances: Tensor<element: Number>, support: Number[]): MinimumTensorWireTree
```

**返回类型**：[`MinimumTensorWireTree`](wire-tree.md#api-20298efcb78a3cdeec2e)

### 示例：求两个站点的连线代价

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { minimumTensorWireTree } from "el:mathematics/geometry/tensors/wire-tree.el"
let distances = Tensor<element: Number>(@[2, 2], @[0, 3, 3, 0])
let tree = minimumTensorWireTree(distances, @[0, 1])
let cost = tree.cost
```

## replayTensorWireTree {#api-ae29caaef556660604e4}

源码：`src/stdlib/mathematics/geometry/tensors/wire-tree.el:163` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/wire-tree.el#L163)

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
