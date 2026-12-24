# collections/graphs/canonical.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 精确图规范化 {#api-4f5fc1267ef5308dee4d}

源码：`src/stdlib/collections/graphs/canonical.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/canonical.el#L1)

对有颜色的有向或无向多重图进行分割细化和逐点个体化，不把颜色细化当成同构判据。

## canonical_graph_labeling {#api-93e7d4469b6304be44b3}

源码：`src/stdlib/collections/graphs/canonical.el:168` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/canonical.el#L168)

返回规范顶点颜色、边表，以及可直接比较的完整结构键；映射按输入顶点编号索引。
同颜色保持、同方向约定的两图同构，当且仅当键逐项相等。高度对称的输入仍可能需要指数搜索。

```el-signature
@bounded(sizes: {v: vertex_count, e: edges.count}, memory: O(v^2 + e))
export fn canonical_graph_labeling(edges: GraphEdge[], vertex_count: Natural, directed: Bool = t, colors: Number[] | nil_t = nil): CanonicalGraph
```

**返回类型**：[`CanonicalGraph`](../../../types.md#api-9fc8873b796b9a51e338)

**复杂度预算（声明值，未验证）**：空间 `O(v^2 + e)`

规模：`v = vertex_count`、`e = edges.count`

### 示例：把改过编号的有向图归到同一表示

```el
import { GraphEdge, canonical_graph_labeling } from "el:collections/graphs/index.el"
let first = canonical_graph_labeling(@[GraphEdge(0, 1)], 3)
let renamed = canonical_graph_labeling(@[GraphEdge(2, 0)], 3)
let same = first.key.count == renamed.key.count
if (same) for (let i = 0; i < first.key.count; i++) if (first.key[i] != renamed.key[i]) same = f
console.stdout.writeLine(same)
```
