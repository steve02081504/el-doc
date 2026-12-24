# collections/graphs/maximum-flow.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 有向网络的最大流 {#api-ece4e573137f0ddd71e9}

源码：`src/stdlib/collections/graphs/maximum-flow.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/maximum-flow.el#L1)

每条输入边独立记录流量，支持平行边、反向边和自环。

## FlowEdge {#api-bfd66dfbe591f27b19b8}

源码：`src/stdlib/collections/graphs/maximum-flow.el:15` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/maximum-flow.el#L15)

有向流网络中的一条边；容量必须有限且非负。两条平行边各有独立的容量。

```el-signature
@assign(mode: "copy")
export class FlowEdge
```

### 示例：为从 0 到 1 的链路设定容量

```el
import { FlowEdge } from "el:collections/graphs/index.el"
let edge = FlowEdge(0, 1, 5)
console.stdout.writeLine(edge.capacity)
```

## ford_fulkerson {#api-eb760617722fdc7bcf82}

源码：`src/stdlib/collections/graphs/maximum-flow.el:230` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/maximum-flow.el#L230)

用深度优先搜索选择增广路径。只接收非负整数容量；每次增广至少增加一单位流量。

```el-signature
@bounded(sizes: {v: vertex_count, e: edges.count}, memory: O(v + e * n))
export fn ford_fulkerson(edges: FlowEdge[], vertex_count: Natural, source: Natural, sink: Natural): MaxFlowResult
```

**返回类型**：[`MaxFlowResult`](../../../types.md#api-243693da04fa51a234c6)

**复杂度预算（声明值，未验证）**：空间 `O(v + e * n)`

规模：`v = vertex_count`、`e = edges.count`

### 示例：计算经过单一中转站的瓶颈流量

```el
import { FlowEdge, ford_fulkerson } from "el:collections/graphs/index.el"
let links = @[FlowEdge(0, 1, 5), FlowEdge(1, 2, 2)]
let flow = ford_fulkerson(links, 3, 0, 2)
console.stdout.writeLine(flow.value)
```

## edmonds_karp {#api-f5f066396c293c9afc7b}

源码：`src/stdlib/collections/graphs/maximum-flow.el:243` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/maximum-flow.el#L243)

用广度优先搜索选择弧数最少的增广路径。支持有限非负有理容量。

```el-signature
@bounded(sizes: {v: vertex_count, e: edges.count}, time: O(v * e * (v + e)), memory: O(v + e * n))
export fn edmonds_karp(edges: FlowEdge[], vertex_count: Natural, source: Natural, sink: Natural): MaxFlowResult
```

**返回类型**：[`MaxFlowResult`](../../../types.md#api-243693da04fa51a234c6)

**复杂度预算（声明值，未验证）**：时间 `O(v * e * (v + e))`；空间 `O(v + e * n)`

规模：`v = vertex_count`、`e = edges.count`

### 示例：合并两条平行边的容量

```el
import { FlowEdge, edmonds_karp } from "el:collections/graphs/index.el"
let links = @[FlowEdge(0, 1, 2), FlowEdge(0, 1, 3)]
let flow = edmonds_karp(links, 2, 0, 1)
console.stdout.writeLine(flow.value)
```

## dinic {#api-7e41cbb5ca2ecee5cc01}

源码：`src/stdlib/collections/graphs/maximum-flow.el:256` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/maximum-flow.el#L256)

在分层残量网络上迭代构造阻塞流。支持有限非负有理容量。

```el-signature
@bounded(sizes: {v: vertex_count, e: edges.count}, time: O(v^2 * (v + e)), memory: O(v + e * n))
export fn dinic(edges: FlowEdge[], vertex_count: Natural, source: Natural, sink: Natural): MaxFlowResult
```

**返回类型**：[`MaxFlowResult`](../../../types.md#api-243693da04fa51a234c6)

**复杂度预算（声明值，未验证）**：时间 `O(v^2 * (v + e))`；空间 `O(v + e * n)`

规模：`v = vertex_count`、`e = edges.count`

### 示例：计算两条分支合流的吞吐量

```el
import { FlowEdge, dinic } from "el:collections/graphs/index.el"
let links = @[FlowEdge(0, 1, 3), FlowEdge(0, 2, 4), FlowEdge(1, 3, 2), FlowEdge(2, 3, 4)]
let flow = dinic(links, 4, 0, 3)
console.stdout.writeLine(flow.value)
```
