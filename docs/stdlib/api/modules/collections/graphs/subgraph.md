# collections/graphs/subgraph.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 精确子图匹配 {#api-14db91a91954720a6509}

源码：`src/stdlib/collections/graphs/subgraph.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/subgraph.el#L1)

顶点编号从零开始；可选数值颜色按值相等匹配。支持自环和平行边。

## vf2_subgraph {#api-06e13f5f0cb828ce628c}

源码：`src/stdlib/collections/graphs/subgraph.el:327` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/subgraph.el#L327)

用 VF2 的已匹配邻接和边界可行性剪枝找一个子图嵌入；返回按模式顶点编号索引的映射，无解为 nil。
induced 为真时，两个已映射顶点间的所有边（包括重数及自环）必须完全一致。

```el-signature
@bounded(sizes: {p: pattern_count, h: host_count, a: pattern_edges.count, b: host_edges.count}, memory: O(p + h + a + b))
export fn vf2_subgraph(pattern_edges: GraphEdge[], pattern_count: Natural, host_edges: GraphEdge[], host_count: Natural, directed: Bool = t,
	induced: Bool = t, pattern_colors: Number[] | nil_t = nil, host_colors: Number[] | nil_t = nil): Number[] | nil_t
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[] | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

**复杂度预算（声明值，未验证）**：空间 `O(p + h + a + b)`

规模：`p = pattern_count`、`h = host_count`、`a = pattern_edges.count`、`b = host_edges.count`

### 示例：非诱导匹配允许宿主环多出一条边

```el
import { GraphEdge, vf2_subgraph } from "el:collections/graphs/index.el"
let path = @[GraphEdge(0, 1), GraphEdge(1, 2)]
let cycle = @[GraphEdge(0, 1), GraphEdge(1, 2), GraphEdge(2, 0)]
console.stdout.writeLine(vf2_subgraph(path, 3, cycle, 3, induced: f) isnot nil_t)
```

## vf2pp_subgraph {#api-9c17dbc9e270ee640faa}

源码：`src/stdlib/collections/graphs/subgraph.el:343` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/subgraph.el#L343)

VF2++ 搜索策略的有向多重图适配：按颜色稀有度、广度层次、已排序邻边与度选点，并按颜色裁剪剩余邻接。

```el-signature
@bounded(sizes: {p: pattern_count, h: host_count, a: pattern_edges.count, b: host_edges.count}, memory: O(p + h + a + b))
export fn vf2pp_subgraph(pattern_edges: GraphEdge[], pattern_count: Natural, host_edges: GraphEdge[], host_count: Natural, directed: Bool = t,
	induced: Bool = t, pattern_colors: Number[] | nil_t = nil, host_colors: Number[] | nil_t = nil): Number[] | nil_t
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[] | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

**复杂度预算（声明值，未验证）**：空间 `O(p + h + a + b)`

规模：`p = pattern_count`、`h = host_count`、`a = pattern_edges.count`、`b = host_edges.count`

### 示例：只匹配标签一致的有向边

```el
import { GraphEdge, vf2pp_subgraph } from "el:collections/graphs/index.el"
let pattern = @[GraphEdge(0, 1)]
let host = @[GraphEdge(0, 1), GraphEdge(2, 1)]
let match = vf2pp_subgraph(pattern, 2, host, 3, pattern_colors: @[7, 8], host_colors: @[0, 8, 7])
if (match isnot nil_t) console.stdout.writeLine(match[0])
```
