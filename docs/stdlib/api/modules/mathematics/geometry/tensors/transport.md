# mathematics/geometry/tensors/transport.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/mathematics.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 张量指标的局部传输 {#api-68cbdd4ac67ad5a20594}

源码：`src/stdlib/mathematics/geometry/tensors/transport.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/transport.el#L1)

构造逐站点的收缩及重排矩阵，把原始张量的一个指标沿共享标签传输到另一个站点。

## tensorAxisTransportMaps {#api-34b33bf15a8e441b62fb}

源码：`src/stdlib/mathematics/geometry/tensors/transport.el:19` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/transport.el#L19)

从原始指标形状和放置构造移动 axis 至 targetSite 的局部矩阵，行表示输出坐标，列表示输入坐标。
输入为 regroup 后的张量和 D_{old,target}(q) 的逐点积；同站传输使用单位张量。

```el-signature
export fn tensorAxisTransportMaps(axisShape: Number[], pointCount: Number, placement: Number[], axis: Number, targetSite: Number): Tensor<element: Number>[]
```

**返回类型**：[`Tensor`](../../../numerical-computing/tensor.md#api-7c7e7cebd20d307966e1)<element: [`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)>[]

### 示例：准备把首轴从站点零移至站点一

```el
import { tensorAxisTransportMaps } from "el:mathematics/geometry/tensors/transport.el"
let maps = tensorAxisTransportMaps(@[2, 2], 2, @[0, 1], 0, 1)
```

## tensorAxisTransport {#api-b33221a9124d3aeaf9b5}

源码：`src/stdlib/mathematics/geometry/tensors/transport.el:81` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/mathematics/geometry/tensors/transport.el#L81)

实际应用共享指标资源及局部限制，得到移动一个原始指标后的站点张量。

```el-signature
export fn tensorAxisTransport(borrow source: Tensor<element: Number>, pointCount: Number, placement: Number[], axis: Number, targetSite: Number): Tensor<element: Number>
```

**返回类型**：[`Tensor`](../../../numerical-computing/tensor.md#api-7c7e7cebd20d307966e1)<element: [`Number`](../../../number/number.md#api-3cc24d3ef702e8652fb4)>

### 示例：将矩阵的两个轴集中到第二个站点

```el
import { Tensor } from "el:numerical-computing/tensor.el"
import { tensorAxisTransport } from "el:mathematics/geometry/tensors/transport.el"
let matrix = Tensor<element: Number>(@[2, 2], @[1, 2, 2, 4])
let moved = tensorAxisTransport(matrix, 2, @[0, 1], 0, 1)
```
