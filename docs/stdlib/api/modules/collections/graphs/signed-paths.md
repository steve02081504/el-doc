# collections/graphs/signed-paths.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 含负权边的最短路径 {#api-553975c227b9d47da5b6}

源码：`src/stdlib/collections/graphs/signed-paths.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/signed-paths.el#L1)

边权用有限的精确 Number；不可达用 nil，不拿数值作哨兵。

## bellman_ford {#api-94a3543770c4f9791348}

源码：`src/stdlib/collections/graphs/signed-paths.el:50` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/signed-paths.el#L50)

单源最短路，接受有限负权。起点可达的负环使整个结果为 nil。
不可达点的距离和前驱为 nil；前驱记录原边下标。

```el-signature
@bounded(sizes: {v: vertex_count, e: edges.count}, time: O(v * (v + e)), memory: O(v + e))
export fn bellman_ford(edges: WeightedEdge[], vertex_count: Natural, start: Natural): ShortestPaths | nil_t
```

**返回类型**：[`ShortestPaths`](../../../types.md#api-e7ae90fc16173c3ff8c2) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

**复杂度预算（声明值，未验证）**：时间 `O(v * (v + e))`；空间 `O(v + e)`

规模：`v = vertex_count`、`e = edges.count`

### 示例：允许负边，并计算单源最短距离

```el
import { WeightedEdge, bellman_ford } from "el:collections/graphs/index.el"
let edges = @[WeightedEdge(0, 1, 4), WeightedEdge(1, 2, -2)]
let paths = bellman_ford(edges, 3, 0)
if (paths isnot nil_t) console.stdout.writeLine(paths.distances[2])
```

## floyd_warshall {#api-dd4ffc7a1c40c12aa4ca}

源码：`src/stdlib/collections/graphs/signed-paths.el:68` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/signed-paths.el#L68)

稠密图的全源最短路。结果按 [源点][终点] 访问；图中任意负环使结果为 nil。

```el-signature
@bounded(sizes: {v: vertex_count, e: edges.count}, time: O(v^3 + e), memory: O(v^2 + e))
export fn floyd_warshall(edges: WeightedEdge[], vertex_count: Natural): (Number | nil_t)[][] | nil_t
```

**返回类型**：([`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333))[][] | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

**复杂度预算（声明值，未验证）**：时间 `O(v^3 + e)`；空间 `O(v^2 + e)`

规模：`v = vertex_count`、`e = edges.count`

### 示例：查看两两距离矩阵中的一条可达路线

```el
import { WeightedEdge, floyd_warshall } from "el:collections/graphs/index.el"
let edges = @[WeightedEdge(0, 1, 4), WeightedEdge(1, 2, -2)]
let distances = floyd_warshall(edges, 3)
if (distances isnot nil_t) console.stdout.writeLine(distances[0][2])
```

## johnson {#api-ccb571ff3ce2ef00fb15}

源码：`src/stdlib/collections/graphs/signed-paths.el:113` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/signed-paths.el#L113)

稀疏图的全源最短路。只建一次邻接表，重赋权后复用 Dijkstra。
图中任意负环使结果为 nil，矩阵中的 nil 表示不可达。

```el-signature
@bounded(sizes: {v: vertex_count, e: edges.count}, time: O(v * (v + e) * log(e)), memory: O(v^2 + e))
export fn johnson(edges: WeightedEdge[], vertex_count: Natural): (Number | nil_t)[][] | nil_t
```

**返回类型**：([`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333))[][] | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

**复杂度预算（声明值，未验证）**：时间 `O(v * (v + e) * log(e))`；空间 `O(v^2 + e)`

规模：`v = vertex_count`、`e = edges.count`

### 示例：在稀疏图的矩阵中检查不可达顶点

```el
import { WeightedEdge, johnson } from "el:collections/graphs/index.el"
let edges = @[WeightedEdge(0, 1, 4), WeightedEdge(1, 2, -2)]
let distances = johnson(edges, 3)
if (distances isnot nil_t) console.stdout.writeLine(distances[2][0] is nil_t)
```
