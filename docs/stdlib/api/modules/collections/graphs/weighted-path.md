# collections/graphs/weighted-path.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 带权边及有界游走 {#api-e1ff34dc374823382cf9}

源码：`src/stdlib/collections/graphs/weighted-path.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/weighted-path.el#L1)

为图算法提供带权有向边，以及按边数或权重限制搜索的辅助函数。

## WeightedEdge {#api-29c8f10154d6ca026075}

源码：`src/stdlib/collections/graphs/weighted-path.el:14` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/weighted-path.el#L14)

带数值权重的有向边。哪些权重有效取决于所用算法，例如 Dijkstra 不接受负权。

```el-signature
export @assign(mode: "copy") class WeightedEdge
```

### 示例：为一条直达边记录代价

```el
import { WeightedEdge } from "el:collections/graphs/index.el"
let edge = WeightedEdge(0, 1, 7)
console.stdout.writeLine(edge.weight)
```
