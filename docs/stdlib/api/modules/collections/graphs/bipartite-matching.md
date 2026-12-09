# collections/graphs/bipartite-matching.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 二分图最大匹配 {#api-4aa39a3a7c9dc74e0d05}

源码：`src/stdlib/collections/graphs/bipartite-matching.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/bipartite-matching.el#L1)

左右顶点各自从零编号；边的 source 在左侧，destination 在右侧。

## hopcroft_karp {#api-fe924954eb09207a4bd0}

源码：`src/stdlib/collections/graphs/bipartite-matching.el:147` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/bipartite-matching.el#L147)

求二分图最大基数匹配。每一项为对侧顶点编号，未匹配时为 nil。
顶点编号分别落在 [0, left_count) 和 [0, right_count)；越界时抛出 RangeError。
平行边允许存在；最优匹配不唯一时，不保证具体配对顺序。

```el-signature
export fn hopcroft_karp(edges: GraphEdge[], left_count: Number, right_count: Number): BipartiteMatching
```

**返回类型**：[`BipartiteMatching`](../../../types.md#api-24556882adf540539f34)

### 示例：从三条候选边找到两对不冲突的匹配

```el
import { GraphEdge, hopcroft_karp } from "el:collections/graphs/index.el"
let edges = @[GraphEdge(0, 0), GraphEdge(0, 1), GraphEdge(1, 0)]
let match = hopcroft_karp(edges, 2, 2)
console.stdout.writeLine(match.count)
```
