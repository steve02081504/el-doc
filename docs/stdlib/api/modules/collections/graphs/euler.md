# collections/graphs/euler.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 欧拉回路 {#api-94b7844e19386fe84ebe}

源码：`src/stdlib/collections/graphs/euler.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/euler.el#L1)



## hierholzer {#api-f6b84adebed0beb729ce}

源码：`src/stdlib/collections/graphs/euler.el:21` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/euler.el#L21)

返回贯穿所有边且每边恰好一次的回路。顶点和原输入边下标均按行走顺序排列。
directed 默认开启；无向边的两个邻接项共享边下标。没有回路时返回 nil。
无边时返回起点自身形成的空回路；零顶点且无指定起点时返回两个空数组。

```el-signature
@bounded(sizes: {v: vertex_count, e: edges.count}, time: O(v + e), memory: O(v + e))
export fn hierholzer(edges: GraphEdge[], vertex_count: Natural, directed: Bool = t, start: Natural | nil_t = nil): EulerCircuit | nil_t
```

**返回类型**：[`EulerCircuit`](../../../types.md#api-29c1d047370c9713adcb) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

**复杂度预算（声明值，未验证）**：时间 `O(v + e)`；空间 `O(v + e)`

规模：`v = vertex_count`、`e = edges.count`

### 示例：从编号 0 出发走完三角形的全部边

```el
import { GraphEdge, hierholzer } from "el:collections/graphs/index.el"
let triangle = @[GraphEdge(0, 1), GraphEdge(1, 2), GraphEdge(2, 0)]
let circuit = hierholzer(triangle, 3, start: 0)
if (circuit isnot nil_t) console.stdout.writeLine(circuit.edge_indices.count)
```
