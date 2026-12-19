# collections/graphs/spanning-forest.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 最小生成森林 {#api-e40be181902e563c61dd}

源码：`src/stdlib/collections/graphs/spanning-forest.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/spanning-forest.el#L1)

边视为无向，允许有限负权及平行边；自环不会入选。

## prim_forest {#api-b180f1b43c95c88d474a}

源码：`src/stdlib/collections/graphs/spanning-forest.el:40` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/spanning-forest.el#L40)

沿最轻的边扩展每个连通分量；结果按原始输入下标标识边，孤立顶点也计作分量。

```el-signature
@bounded(sizes: {v: vertex_count, e: edges.count}, time: O((v + e) * log(e)), memory: O(v + e))
export fn prim_forest(edges: WeightedEdge[], vertex_count: Natural): SpanningForest
```

**返回类型**：[`SpanningForest`](../../../types.md#api-f64b2c5efbb1672e2f48)

**复杂度预算（声明值，未验证）**：时间 `O((v + e) * log(e))`；空间 `O(v + e)`

规模：`v = vertex_count`、`e = edges.count`

### 示例：让孤立顶点保留为单独分量

```el
import { WeightedEdge, prim_forest } from "el:collections/graphs/index.el"
let edges = @[WeightedEdge(0, 1, 4), WeightedEdge(1, 2, 1), WeightedEdge(0, 2, 2)]
let forest = prim_forest(edges, 4)
console.stdout.writeLine(forest.component_count)
```

## kruskal_forest {#api-d7efd917d85e7b248d00}

源码：`src/stdlib/collections/graphs/spanning-forest.el:84` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/spanning-forest.el#L84)

以稳定的权重排序配合并查集构造最小生成森林；不修改输入边表。

```el-signature
@bounded(sizes: {v: vertex_count, e: edges.count}, time: O((v + e) * log(e)), memory: O(v + e))
export fn kruskal_forest(edges: WeightedEdge[], vertex_count: Natural): SpanningForest
```

**返回类型**：[`SpanningForest`](../../../types.md#api-f64b2c5efbb1672e2f48)

**复杂度预算（声明值，未验证）**：时间 `O((v + e) * log(e))`；空间 `O(v + e)`

规模：`v = vertex_count`、`e = edges.count`

### 示例：选更便宜的并行边构造森林

```el
import { WeightedEdge, kruskal_forest } from "el:collections/graphs/index.el"
let edges = @[WeightedEdge(0, 1, 4), WeightedEdge(0, 1, 1), WeightedEdge(1, 2, 2)]
let forest = kruskal_forest(edges, 3)
console.stdout.writeLine(forest.total_weight)
```
