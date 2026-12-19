# collections/graphs/connectivity.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 图连通性 {#api-cf7ab99c6809153e4a3c}

源码：`src/stdlib/collections/graphs/connectivity.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/connectivity.el#L1)

强连通分量、桥和割点。

## tarjan_scc {#api-58f36ecf7c9c0d8b2417}

源码：`src/stdlib/collections/graphs/connectivity.el:19` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/connectivity.el#L19)

在有向图上找强连通分量。分量编号按拓扑序排列；同一分量的成员连续，内部次序不保证。
时间 O(V+E)，使用显式遍历栈，不依赖调用栈深度。

```el-signature
@bounded(sizes: {v: vertex_count, e: edges.count}, time: O(v + e), memory: O(v + e))
export fn tarjan_scc(edges: GraphEdge[], vertex_count: Natural): StrongComponents
```

**返回类型**：[`StrongComponents`](../../../types.md#api-3f55de5ff50009df4373)

**复杂度预算（声明值，未验证）**：时间 `O(v + e)`；空间 `O(v + e)`

规模：`v = vertex_count`、`e = edges.count`

### 示例：识别两个互相可达的顶点和单向尾部

```el
import { GraphEdge, tarjan_scc } from "el:collections/graphs/index.el"
let edges = @[GraphEdge(0, 1), GraphEdge(1, 0), GraphEdge(1, 2)]
let components = tarjan_scc(edges, 3)
console.stdout.writeLine(components.owner[0] == components.owner[1])
console.stdout.writeLine(components.count)
```

## kosaraju_scc {#api-1f092805f44d7df5b414}

源码：`src/stdlib/collections/graphs/connectivity.el:109` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/connectivity.el#L109)

在有向图上找强连通分量；分量编号与成员分组遵循和 Tarjan 相同的拓扑约定。
内部自行构造转置。时间与附加空间 O(V+E)。

```el-signature
@bounded(sizes: {v: vertex_count, e: edges.count}, time: O(v + e), memory: O(v + e))
export fn kosaraju_scc(edges: GraphEdge[], vertex_count: Natural): StrongComponents
```

**返回类型**：[`StrongComponents`](../../../types.md#api-3f55de5ff50009df4373)

**复杂度预算（声明值，未验证）**：时间 `O(v + e)`；空间 `O(v + e)`

规模：`v = vertex_count`、`e = edges.count`

### 示例：区分有向环与孤立顶点

```el
import { GraphEdge, kosaraju_scc } from "el:collections/graphs/index.el"
let cycle = @[GraphEdge(0, 1), GraphEdge(1, 2), GraphEdge(2, 0)]
let components = kosaraju_scc(cycle, 4)
console.stdout.writeLine(components.count)
```

## bridges_and_articulation_points {#api-5092cf2d9a097422ce8f}

源码：`src/stdlib/collections/graphs/connectivity.el:143` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/connectivity.el#L143)

把输入边解释为无向边。返回桥的原始边索引和按编号升序排列的割点。
桥索引的次序不保证。平行边各自独立，自环不属于桥。时间与附加空间 O(V+E)。

```el-signature
@bounded(sizes: {v: vertex_count, e: edges.count}, time: O(v + e), memory: O(v + e))
export fn bridges_and_articulation_points(edges: GraphEdge[], vertex_count: Natural): CutVerticesAndBridges
```

**返回类型**：[`CutVerticesAndBridges`](../../../types.md#api-475c1ad73cfba1fdd42e)

**复杂度预算（声明值，未验证）**：时间 `O(v + e)`；空间 `O(v + e)`

规模：`v = vertex_count`、`e = edges.count`

### 示例：找两段路径之间的关键边与中点

```el
import { GraphEdge, bridges_and_articulation_points } from "el:collections/graphs/index.el"
let edges = @[GraphEdge(0, 1), GraphEdge(1, 2)]
let cuts = bridges_and_articulation_points(edges, 3)
console.stdout.writeLine(cuts.bridges.count)
console.stdout.writeLine(cuts.articulation_points[0])
```
