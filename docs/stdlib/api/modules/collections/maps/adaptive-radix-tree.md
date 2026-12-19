# collections/maps/adaptive-radix-tree.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [AdaptiveRadixTree.constructor](#api-e0d02e13b512ec61cce4)
- [AdaptiveRadixTree.count](#api-be3aebe3f5222c549b24)
- [AdaptiveRadixTree.isEmpty](#api-758aae03fce17ae953bf)
- [AdaptiveRadixTree.rootKind](#api-fffcabb723f91c734b27)
- [AdaptiveRadixTree.set](#api-3f75673a4bf9e27904ea)
- [AdaptiveRadixTree.setText](#api-6d2562b7b54be13234d4)
- [AdaptiveRadixTree.get](#api-06b16ef591d9fa41f930)
- [AdaptiveRadixTree.getText](#api-bd2dd41cb29224f1e050)
- [AdaptiveRadixTree.has](#api-11438cff97aeee14ce69)
- [AdaptiveRadixTree.hasText](#api-752501a7f00657fb9eef)
- [AdaptiveRadixTree.remove](#api-41ca1fea8a914c28a6c4)
- [AdaptiveRadixTree.removeText](#api-21a4018c929c3e86144f)
- [AdaptiveRadixTree.prefixEntries](#api-bfd4ff1f52064fca0291)
- [AdaptiveRadixTree.prefixTextEntries](#api-d75f058f3391d5433784)
- [AdaptiveRadixTree.rangeEntries](#api-69390d6f07ebdf9f8734)
- [AdaptiveRadixTree.rangeTextEntries](#api-e820207fd3b05714112f)
- [AdaptiveRadixTree.minEntry](#api-da6e6b56872c102b2420)
- [AdaptiveRadixTree.maxEntry](#api-9045a59e1daf9769c0e8)
- [AdaptiveRadixTree.clear](#api-bc313b7f792ac0ae185c)

## 进制原生自适应基数树 {#api-7ce91531e671593d5d1f}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L1)

提供按目标寻址单元（`Dyte`，值域 `0 .. addressUnitBase() - 1`）索引的自适应基数树（ART）。
支持路径压缩、四档自适应内部节点布局自动升降级，以及面向大基数目标的稀疏回退机制。

## ArtNodeKind {#api-e8223f1186b1a0a36dbd}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:24` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L24)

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

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:36` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L36)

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
export fn ArtEntry(value: type): type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

**参数**：value 条目值的类型。

### 示例：创建并读取基数树条目

```el
import { ArtEntry, textKeyToBuffer } from "el:collections/maps/adaptive-radix-tree.el"
let entry = ArtEntry<value: Number>(textKeyToBuffer("alpha"), 42)
console.stdout.writeLine(entry.value)
```

## AdaptiveRadixTree {#api-b241ff1b0c0f3bbab61e}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:477` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L477)

进制原生自适应基数树（ART）类型工厂。
以 `Buffer`（每单元为 `0 .. addressUnitBase() - 1` 的目标 `Dyte`）为键，
通过路径压缩与四档自适应节点（`Compact4`、`Sorted16`、`Indexed48`、`Full`）实现有序查找、前缀查询与范围扫描。

```el-signature
export fn AdaptiveRadixTree(value: type): type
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

## AdaptiveRadixTree.constructor {#api-e0d02e13b512ec61cce4}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:494` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L494)

创建一棵空的自适应基数树。

```el-signature
constructor()
```

### 示例：构造空自适应基数树

```el
import { AdaptiveRadixTree } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
console.stdout.writeLine(tree.isEmpty)
```

## AdaptiveRadixTree.count {#api-be3aebe3f5222c549b24}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:507` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L507)

返回当前树中存储的键值对数量。

```el-signature
get count(): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：查询树中条目数量

```el
import { AdaptiveRadixTree } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("alpha", 1)
console.stdout.writeLine(tree.count)
```

## AdaptiveRadixTree.isEmpty {#api-758aae03fce17ae953bf}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:517` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L517)

判断树是否为空。

```el-signature
get isEmpty(): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

### 示例：检查树是否为空

```el
import { AdaptiveRadixTree } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
console.stdout.writeLine(tree.isEmpty)
```

## AdaptiveRadixTree.rootKind {#api-fffcabb723f91c734b27}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:528` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L528)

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

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:587` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L587)

插入或更新指定 `Buffer` 键对应的值。

```el-signature
fn set(key: Buffer, val: value)
```

**参数**：key 目标 `Dyte` 序列键。

**参数**：val 要关联的值。

### 示例：写入 Buffer 键值对

```el
import { AdaptiveRadixTree, textKeyToBuffer } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.set(textKeyToBuffer("alpha"), 1)
console.stdout.writeLine(tree.count)
```

## AdaptiveRadixTree.setText {#api-6d2562b7b54be13234d4}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:600` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L600)

将 `Text` 键按目标寻址单元基数编码后插入或更新对应值。

```el-signature
fn setText(key: Text, val: value)
```

### 示例：写入文本键值对

```el
import { AdaptiveRadixTree } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("alpha", 1)
console.stdout.writeLine(tree.count)
```

## AdaptiveRadixTree.get {#api-06b16ef591d9fa41f930}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:632` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L632)

查找指定 `Buffer` 键对应的值；不存在时返回 `nil`。

```el-signature
fn get(key: Buffer): value | nil_t
```

**返回类型**：[`value`](../../../types.md#api-3063b7bbf6dc10f5fed7) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：按 Buffer 键查找值

```el
import { AdaptiveRadixTree, textKeyToBuffer } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
let key = textKeyToBuffer("alpha")
tree.set(key, 1)
let value = tree.get(key)
```

## AdaptiveRadixTree.getText {#api-bd2dd41cb29224f1e050}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:649` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L649)

查找指定 `Text` 键对应的值；不存在时返回 `nil`。

```el-signature
fn getText(key: Text): value | nil_t
```

**返回类型**：[`value`](../../../types.md#api-3063b7bbf6dc10f5fed7) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：按文本键查找值

```el
import { AdaptiveRadixTree } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("alpha", 1)
let value = tree.getText("alpha")
```

## AdaptiveRadixTree.has {#api-11438cff97aeee14ce69}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:663` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L663)

判断树中是否存在指定的 `Buffer` 键。

```el-signature
fn has(key: Buffer): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

### 示例：检查 Buffer 键是否存在

```el
import { AdaptiveRadixTree, textKeyToBuffer } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
let key = textKeyToBuffer("alpha")
tree.set(key, 1)
console.stdout.writeLine(tree.has(key))
```

## AdaptiveRadixTree.hasText {#api-752501a7f00657fb9eef}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:676` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L676)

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

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:733` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L733)

删除指定 `Buffer` 键，同时按需降级节点布局并重新压缩单子节点路径。

```el-signature
fn remove(key: Buffer): Bool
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

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:748` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L748)

删除指定的 `Text` 键。

```el-signature
fn removeText(key: Text): Bool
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

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:773` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L773)

返回所有以 `prefix` 为前缀的键值对，按 `Dyte` 字典序升序排列。

```el-signature
fn prefixEntries(prefix: Buffer): Entry[]
```

**返回类型**：[`Entry`](../../../types.md#api-8f419db81eb345f1c829)[]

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

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:811` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L811)

返回所有以指定 `Text` 编码前缀开头的键值对，按字典序升序排列。

```el-signature
fn prefixTextEntries(prefix: Text): Entry[]
```

**返回类型**：[`Entry`](../../../types.md#api-8f419db81eb345f1c829)[]

### 示例：按文本前缀查询条目

```el
import { AdaptiveRadixTree } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("app", 1)
tree.setText("apple", 2)
let matches = tree.prefixTextEntries("app")
console.stdout.writeLine(matches.count)
```

## AdaptiveRadixTree.rangeEntries {#api-69390d6f07ebdf9f8734}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:853` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L853)

返回所有位于闭区间 `[low, high]` 内的键值对，按 `Dyte` 字典序升序排列。

```el-signature
fn rangeEntries(low: Buffer, high: Buffer): Entry[]
```

**返回类型**：[`Entry`](../../../types.md#api-8f419db81eb345f1c829)[]

### 示例：按 Buffer 键区间扫描条目

```el
import { AdaptiveRadixTree, textKeyToBuffer } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("a", 1)
tree.setText("b", 2)
tree.setText("d", 4)
let items = tree.rangeEntries(textKeyToBuffer("a"), textKeyToBuffer("c"))
console.stdout.writeLine(items.count)
```

## AdaptiveRadixTree.rangeTextEntries {#api-e820207fd3b05714112f}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:874` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L874)

返回所有位于 `Text` 编码闭区间 `[low, high]` 内的键值对，按字典序升序排列。

```el-signature
fn rangeTextEntries(low: Text, high: Text): Entry[]
```

**返回类型**：[`Entry`](../../../types.md#api-8f419db81eb345f1c829)[]

### 示例：按文本键区间扫描条目

```el
import { AdaptiveRadixTree } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("a", 1)
tree.setText("b", 2)
tree.setText("d", 4)
let items = tree.rangeTextEntries("a", "c")
console.stdout.writeLine(items.count)
```

## AdaptiveRadixTree.minEntry {#api-da6e6b56872c102b2420}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:888` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L888)

返回键最小的条目；空树返回 `nil`。

```el-signature
fn minEntry(): Entry | nil_t
```

**返回类型**：[`Entry`](../../../types.md#api-8f419db81eb345f1c829) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：获取最小键条目

```el
import { AdaptiveRadixTree } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("b", 2)
tree.setText("a", 1)
let first = tree.minEntry()
```

## AdaptiveRadixTree.maxEntry {#api-9045a59e1daf9769c0e8}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:916` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L916)

返回键最大的条目；空树返回 `nil`。

```el-signature
fn maxEntry(): Entry | nil_t
```

**返回类型**：[`Entry`](../../../types.md#api-8f419db81eb345f1c829) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：获取最大键条目

```el
import { AdaptiveRadixTree } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("a", 1)
tree.setText("b", 2)
let last = tree.maxEntry()
```

## AdaptiveRadixTree.clear {#api-bc313b7f792ac0ae185c}

源码：`src/stdlib/collections/maps/adaptive-radix-tree.el:946` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/adaptive-radix-tree.el#L946)

清空树中所有条目并重置计数。

```el-signature
fn clear()
```

### 示例：清空自适应基数树

```el
import { AdaptiveRadixTree } from "el:collections/maps/adaptive-radix-tree.el"
let tree = AdaptiveRadixTree<value: Number>()
tree.setText("alpha", 1)
tree.clear()
console.stdout.writeLine(tree.isEmpty)
```
