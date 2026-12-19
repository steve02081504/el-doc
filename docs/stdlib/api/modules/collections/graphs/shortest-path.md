# collections/graphs/shortest-path.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 非负权最短路 {#api-dac99a1dddf1be46b095}

源码：`src/stdlib/collections/graphs/shortest-path.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/shortest-path.el#L1)

支持稠密顶点编号的有向图；平行边的前驱按输入边下标区分。

## dijkstra {#api-2754942da5c66f3eae9b}

源码：`src/stdlib/collections/graphs/shortest-path.el:96` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/shortest-path.el#L96)

返回从 start 到各个顶点的最短距离及前驱边。不可达用 nil；拒绝任何非有限或负权边。

```el-signature
@bounded(sizes: {v: vertex_count, e: edges.count}, time: O((v + e) * log(e)), memory: O(v + e))
export fn dijkstra(edges: WeightedEdge[], vertex_count: Natural, start: Natural): ShortestPaths
```

**返回类型**：[`ShortestPaths`](../../../types.md#api-e7ae90fc16173c3ff8c2)

**复杂度预算（声明值，未验证）**：时间 `O((v + e) * log(e))`；空间 `O(v + e)`

规模：`v = vertex_count`、`e = edges.count`

### 示例：找出比直达边更便宜的两跳路径

```el
import { WeightedEdge, dijkstra } from "el:collections/graphs/index.el"
let edges = @[WeightedEdge(0, 1, 4), WeightedEdge(0, 2, 1), WeightedEdge(2, 1, 1)]
let paths = dijkstra(edges, 3, 0)
console.stdout.writeLine(paths.distances[1])
```

## zero_one_bfs {#api-f5270a2c8000194adacd}

源码：`src/stdlib/collections/graphs/shortest-path.el:113` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/shortest-path.el#L113)

只接受边权恰为 0 或 1 的图。零权改进压到队首，一权压到队尾。

```el-signature
@bounded(sizes: {v: vertex_count, e: edges.count}, time: O(v + e), memory: O(v + e))
export fn zero_one_bfs(edges: WeightedEdge[], vertex_count: Natural, start: Natural): ShortestPaths
```

**返回类型**：[`ShortestPaths`](../../../types.md#api-e7ae90fc16173c3ff8c2)

**复杂度预算（声明值，未验证）**：时间 `O(v + e)`；空间 `O(v + e)`

规模：`v = vertex_count`、`e = edges.count`

### 示例：求从起点出发最少经过多少条收费边

```el
import { WeightedEdge, zero_one_bfs } from "el:collections/graphs/index.el"
let links = @[WeightedEdge(0, 1, 0), WeightedEdge(1, 2, 1), WeightedEdge(2, 3, 0)]
let paths = zero_one_bfs(links, 4, 0)
console.stdout.writeLine(paths.distances[3])
```

## a_star {#api-fef35e0b72ee4454f13f}

源码：`src/stdlib/collections/graphs/shortest-path.el:159` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/shortest-path.el#L159)

返回从 start 到 goal 的路径，不可达返回 nil。与 Dijkstra 同样拒绝负权边。
heuristic(vertex) 必须稳定、不改输入且不高估到目标的距离；有限非负，且目标处为零。
不高估由调用方保证；不要求相邻顶点的估计一致。此时顶点可反复重开，不能沿用 Dijkstra 的堆大小与工作量预算。

```el-signature
export fn a_star(edges: WeightedEdge[], vertex_count: Natural, start: Natural, goal: Natural, heuristic): GraphPath | nil_t
```

**返回类型**：[`GraphPath`](../../../types.md#api-b60bdac36a94dcc1016b) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：用到终点的估价找出三顶点路线

```el
import { WeightedEdge, a_star } from "el:collections/graphs/index.el"
let links = @[WeightedEdge(0, 1, 2), WeightedEdge(1, 2, 2), WeightedEdge(0, 2, 5)]
let estimates: Number[] = @[4, 2, 0]
let route = a_star(links, 3, 0, 2, vertex => estimates[vertex])
if (route isnot nil_t) console.stdout.writeLine(route.distance)
```
