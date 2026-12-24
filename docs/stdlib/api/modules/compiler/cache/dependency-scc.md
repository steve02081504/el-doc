# compiler/cache/dependency-scc.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/compiler.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 依赖强连通分量与决策序列缓存 {#api-9d2a5741d785a153c250}

源码：`src/stdlib/compiler/cache/dependency-scc.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/compiler/cache/dependency-scc.el#L1)

提供基于 Kosaraju 算法的依赖图强连通分量凝聚、内容摘要计算与程序无关静态分支决策序列编解码。

## DependencySccNode {#api-8dce538d918bf03a8001}

源码：`src/stdlib/compiler/cache/dependency-scc.el:21` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/compiler/cache/dependency-scc.el#L21)

依赖图中的具名模块节点，记录模块标识与自身内容摘要。

```el-signature
@assign(mode: "shared")
export class DependencySccNode
```

### 示例：构造依赖图模块节点

```el
import { DependencySccNode } from "el:compiler/cache/dependency-scc.el"
let node = DependencySccNode("app.el", "d1")
console.stdout.writeLine(node.id)
```

## DependencySccComponent {#api-c4ba2e775c21c53e18ae}

源码：`src/stdlib/compiler/cache/dependency-scc.el:40` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/compiler/cache/dependency-scc.el#L40)

凝聚后的强连通分量节点，包含按标识排序的成员、去重后的直接出边分量下标与内容摘要。

```el-signature
@assign(mode: "shared")
export class DependencySccComponent
```

### 示例：构造强连通分量节点

```el
import { DependencySccComponent, DependencySccNode } from "el:compiler/cache/dependency-scc.el"
let comp = DependencySccComponent(0, @[DependencySccNode("app.el", "d1")], @[], "c0")
console.stdout.writeLine(comp.index)
```

## DependencySccGraph {#api-e7f069c2c87483d34a9f}

源码：`src/stdlib/compiler/cache/dependency-scc.el:68` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/compiler/cache/dependency-scc.el#L68)

依赖图强连通分量凝聚器与缓存摘要查询表。
完整源图只凝聚一次，每个强连通分量只保存自身成员摘要与直接出边分量摘要，避免传递闭包的 O(N^2) 复制。

```el-signature
@assign(mode: "shared")
export class DependencySccGraph
```

### 示例：凝聚模块依赖图并查询分量数量

```el
import { DependencySccGraph } from "el:compiler/cache/dependency-scc.el"
let graph = DependencySccGraph()
graph.addNode("a.el", "h1")
graph.addNode("b.el", "h2")
graph.addEdge("a.el", "b.el")
graph.condense()
console.stdout.writeLine(graph.components().count)
```

## DecisionSequence {#api-fb54ff1f1bfade81e5b5}

源码：`src/stdlib/compiler/cache/dependency-scc.el:282` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/compiler/cache/dependency-scc.el#L282)

程序无关的静态分支选择序列。仅保存按源码位置顺序记录的分支下标，不含指针或单次编译编号。

```el-signature
@assign(mode: "shared")
export class DecisionSequence
```

### 示例：记录并编解码静态分支决策序列

```el
import { DecisionSequence } from "el:compiler/cache/dependency-scc.el"
let seq = DecisionSequence()
seq.record(0)
seq.record(2)
let decoded = DecisionSequence.decode(seq.encode())
console.stdout.writeLine(decoded isnot nil_t)
```
