# collections/graphs/internal/adjacency.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/collections.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 稠密编号图的邻接表 {#api-2c58a9f4236461cad707}

源码：`src/stdlib/collections/graphs/internal/adjacency.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/internal/adjacency.el#L1)



## GraphEdge {#api-a6fdc126c1e48d0b6a5b}

源码：`src/stdlib/collections/graphs/internal/adjacency.el:14` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/graphs/internal/adjacency.el#L14)

不带权的有向边，保存起点和终点编号。可用的编号范围由使用该边的图决定。

```el-signature
@assign(mode: "copy")
export class GraphEdge
```

### 示例：记录从顶点 0 到顶点 2 的边

```el
import { GraphEdge } from "el:collections/graphs/index.el"
let edge = GraphEdge(0, 2)
console.stdout.writeLine(edge.destination)
```
