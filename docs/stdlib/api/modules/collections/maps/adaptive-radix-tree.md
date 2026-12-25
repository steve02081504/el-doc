# collections/maps/adaptive-radix-tree.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [AdaptiveRadixTree.count](#api-be3aebe3f5222c549b24)
- [AdaptiveRadixTree.rootKind](#api-fffcabb723f91c734b27)
- [AdaptiveRadixTree.set](#api-3f75673a4bf9e27904ea)
- [AdaptiveRadixTree.setText](#api-6d2562b7b54be13234d4)
- [AdaptiveRadixTree.getText](#api-bd2dd41cb29224f1e050)
- [AdaptiveRadixTree.hasText](#api-752501a7f00657fb9eef)
- [AdaptiveRadixTree.remove](#api-41ca1fea8a914c28a6c4)
- [AdaptiveRadixTree.removeText](#api-21a4018c929c3e86144f)
- [AdaptiveRadixTree.prefixEntries](#api-bfd4ff1f52064fca0291)
- [AdaptiveRadixTree.prefixTextEntries](#api-d75f058f3391d5433784)
- [AdaptiveRadixTree.range](#api-5e5e8735b13e8587a8a8)
- [AdaptiveRadixTree.rangeClosed](#api-28965c6b8dac14f3594d)
- [AdaptiveRadixTree.rangeText](#api-a59c2ce4637f337a7118)
- [AdaptiveRadixTree.rangeTextClosed](#api-9302307924133eaccb86)
- [AdaptiveRadixTree.minEntry](#api-da6e6b56872c102b2420)
- [AdaptiveRadixTree.maxEntry](#api-9045a59e1daf9769c0e8)
- [AdaptiveRadixTree.clear](#api-bc313b7f792ac0ae185c)

## 进制原生自适应基数树 {#api-7ce91531e671593d5d1f}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L1)

提供按目标寻址单元（`Dyte`，值域 `0 .. addressUnitBase() - 1`）索引的自适应基数树（ART）。
支持路径压缩、四档自适应内部节点布局自动升降级，以及面向大基数目标的稀疏回退机制。

## ArtNodeKind {#api-e8223f1186b1a0a36dbd}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:28` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L28)

自适应基数树节点的当前布局档位。

```el-signature
export enum ArtNodeKind
```

### 示例：检查根节点布局档位

```el
import { AdaptiveRadixTree, ArtNodeKind } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("alpha", 1)
console.stdout.writeLine(tree.rootKind == ArtNodeKind.Leaf)
```

## textKeyToBuffer {#api-b53c79d271b994cb4a83}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:39` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L39)

将 `Text` 按目标寻址单元基数 `addressUnitBase()` 编码为保序大端 `Buffer` 键。

```el-signature
export fn textKeyToBuffer(text: Text): Buffer
```

**返回类型**：[`Buffer`](../../streams/buffer.md#api-80af2b4a017fc9c8d506)

**参数**：text 待编码的文本键。

**返回值**：可直接用于自适应基数树并保持 Unicode 标量字典序的 `Buffer`。

### 示例：将文本键编码为保序 Buffer

```el
import { textKeyToBuffer } from "el:collections/maps/adaptive-radix-tree.el"
let key = textKeyToBuffer("alpha")
console.stdout.writeLine(key.count)
```

## ArtEntry {#api-df518041e19d7dae3bd7}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:127` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L127)

自适应基数树中的键值对条目，包含 `Buffer` 键与对应值。

```el-signature
export fn ArtEntry<value: type>: type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

**参数**：value 条目值的类型。

### 示例：创建并读取基数树条目

```el
import { ArtEntry, textKeyToBuffer } from "el:collections/maps/adaptive-radix-tree.el"
let entry = ArtEntry<value: Number>(textKeyToBuffer("alpha"), 72)
console.stdout.writeLine(entry.value)
```

## AdaptiveRadixTree {#api-b241ff1b0c0f3bbab61e}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:466` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L466)

进制原生自适应基数树（ART）类型工厂。
以 `Buffer`（每单元为 `0 .. addressUnitBase() - 1` 的目标 `Dyte`）为键，
通过路径压缩与四档自适应节点（`Compact4`、`Sorted16`、`Indexed48`、`Full`）实现有序查找、前缀查询与范围扫描。

```el-signature
export fn AdaptiveRadixTree<value: type>: type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

**参数**：value 存储的值类型。

### 示例：插入文本键并按前缀查询

```el
import { AdaptiveRadixTree } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("app", 1)
tree.setText("apple", 2)
console.stdout.writeLine(tree.prefixTextEntries("app").count)
```

## AdaptiveRadixTree.count {#api-be3aebe3f5222c549b24}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:490` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L490)

返回当前树中存储的键值对数量。

```el-signature
override get count(): NativeStorageSize
```

**返回类型**：[`NativeStorageSize`](../../../types.md#api-5cf6bd5ee78fdce6d0c6)

### 示例：查询树中条目数量

```el
import { AdaptiveRadixTree } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("alpha", 1)
console.stdout.writeLine(tree.count)
```

## AdaptiveRadixTree.rootKind {#api-fffcabb723f91c734b27}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:500` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L500)

返回根节点的当前布局档位；空树返回 `nil`。

```el-signature
get rootKind(): ArtNodeKind | nil_t
```

**返回类型**：[`ArtNodeKind`](adaptive-radix-tree.md#api-e8223f1186b1a0a36dbd) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：查看根节点当前布局档位

```el
import { AdaptiveRadixTree } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("a", 1)
let kind = tree.rootKind
```

## AdaptiveRadixTree.set {#api-3f75673a4bf9e27904ea}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:559` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L559)

插入或更新指定 `Buffer` 键对应的值。

```el-signature
@discardable override fn set(lookupKey: Buffer, newValue: value): MapChange
```

**返回类型**：[`MapChange`](../../../types.md#api-f5401a94f1b88df288ca)

**参数**：lookupKey 目标 `Dyte` 序列键。

**参数**：newValue 要关联的值。

**返回值**：新增返回 `.Inserted`，覆盖返回 `.Replaced`。

### 示例：写入 Buffer 键值对

```el
import { AdaptiveRadixTree, textKeyToBuffer } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.set(textKeyToBuffer("alpha"), 1)
console.stdout.writeLine(tree.count)
```

## AdaptiveRadixTree.setText {#api-6d2562b7b54be13234d4}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:573` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L573)

将 `Text` 键按目标寻址单元基数编码后插入或更新对应值。

```el-signature
@discardable fn setText(key: Text, item: value): MapChange
```

**返回类型**：[`MapChange`](../../../types.md#api-f5401a94f1b88df288ca)

### 示例：写入文本键值对

```el
import { AdaptiveRadixTree } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("alpha", 1)
console.stdout.writeLine(tree.count)
```

## AdaptiveRadixTree.getText {#api-bd2dd41cb29224f1e050}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:611` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L611)

查找指定 `Text` 键对应的值；不存在时返回 `nil`。

```el-signature
fn getText(key: Text): value | nil_t
```

**返回类型**：`value` | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

未解析：`value`

### 示例：按文本键查找值

```el
import { AdaptiveRadixTree } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("alpha", 1)
let value = tree.getText("alpha")
```

## AdaptiveRadixTree.hasText {#api-752501a7f00657fb9eef}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:623` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L623)

判断树中是否存在指定的 `Text` 键。

```el-signature
fn hasText(key: Text): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

### 示例：检查文本键是否存在

```el
import { AdaptiveRadixTree } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("alpha", 1)
console.stdout.writeLine(tree.hasText("alpha"))
```

## AdaptiveRadixTree.remove {#api-41ca1fea8a914c28a6c4}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:679` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L679)

删除指定 `Buffer` 键，同时按需降级节点布局并重新压缩单子节点路径。

```el-signature
@discardable override fn remove(lookupKey: Buffer): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**返回值**：键存在并成功删除时返回 `t`，否则返回 `f`。

### 示例：删除 Buffer 键

```el
import { AdaptiveRadixTree, textKeyToBuffer } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
let key = textKeyToBuffer("alpha")
tree.set(key, 1)
console.stdout.writeLine(tree.remove(key))
```

## AdaptiveRadixTree.removeText {#api-21a4018c929c3e86144f}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:693` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L693)

删除指定的 `Text` 键。

```el-signature
@discardable fn removeText(key: Text): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

### 示例：删除文本键

```el
import { AdaptiveRadixTree } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("alpha", 1)
console.stdout.writeLine(tree.removeText("alpha"))
```

## AdaptiveRadixTree.prefixEntries {#api-bfd4ff1f52064fca0291}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:717` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L717)

返回所有以 `prefix` 为前缀的键值对，按 `Dyte` 字典序升序排列。

```el-signature
fn prefixEntries(prefix: Buffer): Entry[]
```

**返回类型**：`Entry`[]

未解析：`Entry`

### 示例：按 Buffer 前缀查询条目

```el
import { AdaptiveRadixTree, textKeyToBuffer } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("app", 1)
tree.setText("apple", 2)
let matches = tree.prefixEntries(textKeyToBuffer("app"))
console.stdout.writeLine(matches.count)
```

## AdaptiveRadixTree.prefixTextEntries {#api-d75f058f3391d5433784}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:754` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L754)

返回所有以指定 `Text` 编码前缀开头的键值对，按字典序升序排列。

```el-signature
fn prefixTextEntries(prefix: Text): Entry[]
```

**返回类型**：`Entry`[]

未解析：`Entry`

### 示例：按文本前缀查询条目

```el
import { AdaptiveRadixTree } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("app", 1)
tree.setText("apple", 2)
let matches = tree.prefixTextEntries("app")
console.stdout.writeLine(matches.count)
```

## AdaptiveRadixTree.range {#api-5e5e8735b13e8587a8a8}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:794` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L794)

返回所有位于半开区间 `[start, end)` 内的键值对，按 `Dyte` 字典序升序排列。

```el-signature
fn range(start: Buffer, end: Buffer): Entry[]
```

**返回类型**：`Entry`[]

未解析：`Entry`

### 示例：按 Buffer 半开区间扫描条目

```el
import { AdaptiveRadixTree, textKeyToBuffer } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("a", 1)
tree.setText("b", 2)
tree.setText("c", 3)
let items = tree.range(textKeyToBuffer("a"), textKeyToBuffer("c"))
console.stdout.writeLine(items.count)
```

## AdaptiveRadixTree.rangeClosed {#api-28965c6b8dac14f3594d}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:814` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L814)

返回所有位于闭区间 `[low, high]` 内的键值对，按 `Dyte` 字典序升序排列。

```el-signature
fn rangeClosed(low: Buffer, high: Buffer): Entry[]
```

**返回类型**：`Entry`[]

未解析：`Entry`

### 示例：按 Buffer 闭区间扫描条目

```el
import { AdaptiveRadixTree, textKeyToBuffer } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("a", 1)
tree.setText("b", 2)
tree.setText("d", 4)
let items = tree.rangeClosed(textKeyToBuffer("a"), textKeyToBuffer("c"))
console.stdout.writeLine(items.count)
```

## AdaptiveRadixTree.rangeText {#api-a59c2ce4637f337a7118}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:838` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L838)

返回所有位于 `Text` 编码半开区间 `[start, end)` 内的键值对，按字典序升序排列。

```el-signature
fn rangeText(start: Text, end: Text): Entry[]
```

**返回类型**：`Entry`[]

未解析：`Entry`

### 示例：按文本半开区间扫描条目

```el
import { AdaptiveRadixTree } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("a", 1)
tree.setText("b", 2)
tree.setText("c", 3)
let items = tree.rangeText("a", "c")
console.stdout.writeLine(items.count)
```

## AdaptiveRadixTree.rangeTextClosed {#api-9302307924133eaccb86}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:853` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L853)

返回所有位于 `Text` 编码闭区间 `[low, high]` 内的键值对，按字典序升序排列。

```el-signature
fn rangeTextClosed(low: Text, high: Text): Entry[]
```

**返回类型**：`Entry`[]

未解析：`Entry`

### 示例：按文本闭区间扫描条目

```el
import { AdaptiveRadixTree } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("a", 1)
tree.setText("b", 2)
tree.setText("d", 4)
let items = tree.rangeTextClosed("a", "c")
console.stdout.writeLine(items.count)
```

## AdaptiveRadixTree.minEntry {#api-da6e6b56872c102b2420}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:866` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L866)

返回键最小的条目；空树返回 `nil`。

```el-signature
fn minEntry(): Entry | nil_t
```

**返回类型**：`Entry` | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

未解析：`Entry`

### 示例：获取最小键条目

```el
import { AdaptiveRadixTree } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("b", 2)
tree.setText("a", 1)
let first = tree.minEntry()
```

## AdaptiveRadixTree.maxEntry {#api-9045a59e1daf9769c0e8}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:893` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L893)

返回键最大的条目；空树返回 `nil`。

```el-signature
fn maxEntry(): Entry | nil_t
```

**返回类型**：`Entry` | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

未解析：`Entry`

### 示例：获取最大键条目

```el
import { AdaptiveRadixTree } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("a", 1)
tree.setText("b", 2)
let last = tree.maxEntry()
```

## AdaptiveRadixTree.clear {#api-bc313b7f792ac0ae185c}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:924` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L924)

清空树中所有条目并重置计数。

```el-signature
override fn clear()
```

### 示例：清空自适应基数树

```el
import { AdaptiveRadixTree } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("alpha", 1)
tree.clear()
console.stdout.writeLine(tree.isEmpty)
```
