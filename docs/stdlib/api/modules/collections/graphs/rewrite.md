# collections/graphs/rewrite.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 有向多重图重写 {#api-abfd06b318f42edae945}

源码：`src/stdlib/collections/graphs/rewrite.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/rewrite.el#L1)

规则为左图与右图通过公共部分相连；公共顶点和公共边用显式编号对应，不会混淆平行边。

## GraphCorrespondence {#api-bd4fbaba2f1c68614e2f}

源码：`src/stdlib/collections/graphs/rewrite.el:14` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/rewrite.el#L14)

对应重写规则左右图中保留的同一个顶点或同一条边。两个编号分别属于各自的图。

```el-signature
@assign(mode: "copy")
export class GraphCorrespondence
```

### 示例：将左图顶点 2 对应到右图顶点 0

```el
import { GraphCorrespondence } from "el:collections/graphs/index.el"
let vertex = GraphCorrespondence(2, 0)
console.stdout.writeLine(vertex.right)
```

## GraphRewriteRule {#api-53a214865b885e044b5d}

源码：`src/stdlib/collections/graphs/rewrite.el:33` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/rewrite.el#L33)

给出重写前后的有向图，以及两侧保留项的编号对应。边的编号是各自输入数组中的位置。

```el-signature
@assign(mode: "shared")
export class GraphRewriteRule
```

### 示例：一条规则只保留左图的顶点 0

```el
import { GraphEdge, GraphCorrespondence, GraphRewriteRule } from "el:collections/graphs/index.el"
let left = @[GraphEdge(0, 1)]
let rule = GraphRewriteRule(2, left, 1, @[], @[GraphCorrespondence(0, 0)], @[])
console.stdout.writeLine(rule.kept_vertices.count)
```

## graph_rewrite_dpo {#api-63c193ad0e0b68b9532c}

源码：`src/stdlib/collections/graphs/rewrite.el:197` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/rewrite.el#L197)

对指定单射匹配应用双推出规则；存在悬挂边时返回 nil，不修改输入。
匹配数组分别按左图顶点和边的编号索引。无效对应、越界及非单射匹配抛出 RangeError。

```el-signature
@bounded(sizes: {v: host_count, e: host_edges.count, l: rule.left_count, r: rule.right_count, a: rule.left_edges.count, b: rule.right_edges.count}, time: O(v + e + l + r + a + b), memory: O(v + e + l + r + a + b))
export fn graph_rewrite_dpo(host_edges: GraphEdge[], host_count: Number, rule: GraphRewriteRule, vertex_match: Number[], edge_match: Number[]): GraphRewriteResult | nil_t
```

**返回类型**：[`GraphRewriteResult`](../../../types.md#api-13d8e1bcc6fbf228524c) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

**复杂度预算（声明值，未验证）**：时间 `O(v + e + l + r + a + b)`；空间 `O(v + e + l + r + a + b)`

规模：`v = host_count`、`e = host_edges.count`、`l = rule.left_count`、`r = rule.right_count`、`a = rule.left_edges.count`、`b = rule.right_edges.count`

### 示例：拒绝删除仍有未匹配入边的顶点

```el
import { GraphEdge, GraphCorrespondence, GraphRewriteRule, graph_rewrite_dpo } from "el:collections/graphs/index.el"
let left = @[GraphEdge(0, 1), GraphEdge(1, 1)]
let right = @[GraphEdge(2, 0), GraphEdge(0, 0), GraphEdge(0, 1)]
let rule = GraphRewriteRule(2, left, 3, right, @[GraphCorrespondence(1, 0)], @[GraphCorrespondence(1, 1)])
let host = @[GraphEdge(0, 1), GraphEdge(1, 1), GraphEdge(2, 0), GraphEdge(0, 0)]
let rewritten = graph_rewrite_dpo(host, 3, rule, @[0, 1], @[0, 1])
console.stdout.writeLine(rewritten is nil_t)
```

## graph_rewrite_spo {#api-030402eb01923335d1b0}

源码：`src/stdlib/collections/graphs/rewrite.el:214` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/rewrite.el#L214)

对指定单射匹配应用单推出规则；自动删除原图中连接到被删顶点的悬挂边。
结果给出宿主和右图的重编号，宿主中已删除的项映射到 nil。

```el-signature
@bounded(sizes: {v: host_count, e: host_edges.count, l: rule.left_count, r: rule.right_count, a: rule.left_edges.count, b: rule.right_edges.count}, time: O(v + e + l + r + a + b), memory: O(v + e + l + r + a + b))
export fn graph_rewrite_spo(host_edges: GraphEdge[], host_count: Number, rule: GraphRewriteRule, vertex_match: Number[], edge_match: Number[]): GraphRewriteResult
```

**返回类型**：[`GraphRewriteResult`](../../../types.md#api-13d8e1bcc6fbf228524c)

**复杂度预算（声明值，未验证）**：时间 `O(v + e + l + r + a + b)`；空间 `O(v + e + l + r + a + b)`

规模：`v = host_count`、`e = host_edges.count`、`l = rule.left_count`、`r = rule.right_count`、`a = rule.left_edges.count`、`b = rule.right_edges.count`

### 示例：删除顶点时同时去掉附着边

```el
import { GraphEdge, GraphCorrespondence, GraphRewriteRule, graph_rewrite_spo } from "el:collections/graphs/index.el"
let left = @[GraphEdge(0, 1), GraphEdge(1, 1)]
let right = @[GraphEdge(2, 0), GraphEdge(0, 0), GraphEdge(0, 1)]
let rule = GraphRewriteRule(2, left, 3, right, @[GraphCorrespondence(1, 0)], @[GraphCorrespondence(1, 1)])
let host = @[GraphEdge(0, 1), GraphEdge(1, 1), GraphEdge(2, 0), GraphEdge(0, 0)]
let rewritten = graph_rewrite_spo(host, 3, rule, @[0, 1], @[0, 1])
console.stdout.writeLine(rewritten.host_edges[2] is nil_t)
```
