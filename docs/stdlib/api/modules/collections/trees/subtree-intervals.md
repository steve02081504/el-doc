# collections/trees/subtree-intervals.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 树区间索引 {#api-1ee1d11e23264c68a37a}

源码：`src/stdlib/collections/trees/subtree-intervals.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/trees/subtree-intervals.el#L1)

在共享 DFS 事件骨架上为稳定整数键的树建立子树区间。

## SubtreeIntervalIndex {#api-1eb0061b759a5fb3e533}

源码：`src/stdlib/collections/trees/subtree-intervals.el:24` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/trees/subtree-intervals.el#L24)

从根键和直接子键遍历构建子树区间索引。

```el-signature
@assign(mode: "shared")
export class SubtreeIntervalIndex
```

**参数**：nodeCount 节点键上界；有效键是 [0, nodeCount) 内的整数。

**参数**：root 根键；nodeCount 为零时忽略。

**参数**：childrenOf 返回给定键的直接子节点键数组；不保留返回的数组。子节点顺序只影响区间编号，不影响祖先关系。

**返回值**：可按祖先关系查询的索引。

**失败与异常**：节点数、根键或子键非法，或同一键从根被到达多次时抛出 SubtreeIntervalError。

### 示例：查询树中的祖先关系

```el
let children: Number[][] = @[@[1, 2], @[], @[]]
let index = SubtreeIntervalIndex(3, 0, (key: Number): Number[] => children[key])
console.stdout.writeLine(index.contains(0, 2))
```

## subtreeIntervalBounds {#api-0bf33e80c12d2d598be0}

源码：`src/stdlib/collections/trees/subtree-intervals.el:69` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/trees/subtree-intervals.el#L69)

直接构建调用方拥有的稠密子树区间表，不经索引包装和数组复制。

```el-signature
export fn subtreeIntervalBounds(count: Number, root: Number, childrenOf: fn(key: Number): Number[]): (Number | nil_t)[]
```

**返回类型**：([`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333))[]

**参数**：count 节点键上界；有效键是 [0, count) 内的整数。

**参数**：root 根键；count 为零时忽略。

**参数**：childrenOf 返回给定键的直接子节点键数组；不保留返回的数组。

**返回值**：每个节点两个端点；未索引键保持 nil。

**失败与异常**：节点数、根键或子键非法，或同一键从根被到达多次时抛出 SubtreeIntervalError。

### 示例：读取根节点的半开区间

```el
let children: Number[][] = @[@[1], @[]]
let bounds = subtreeIntervalBounds(2, 0, (key: Number): Number[] => children[key])
console.stdout.writeLine(bounds[0], ", ", bounds[1])
```

```text
0, 2
```
