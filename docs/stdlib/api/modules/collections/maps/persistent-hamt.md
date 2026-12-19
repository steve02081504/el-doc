# collections/maps/persistent-hamt.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [PersistentHamt.empty](#api-4c6af8e22cd9fe99481a)
- [PersistentHamt.count](#api-59e91b1a1292ff5abf57)
- [PersistentHamt.isEmpty](#api-3a7b74e2beedad414735)
- [PersistentHamt.branchDigits](#api-e609419085101f82e163)
- [PersistentHamt.branchFactor](#api-6fefdb452c69378496fa)
- [PersistentHamt.get](#api-4c33f57d4cb61ebabd0d)
- [PersistentHamt.has](#api-ca6592afa5dceda42e28)
- [PersistentHamt.set](#api-3d174c4ed6590af03bcf)
- [PersistentHamt.remove](#api-bec31518b75a89537d6f)
- [PersistentHamt.forEach](#api-f88725641c4a9910feca)
- [PersistentHamt.entries](#api-7ee3a86993a94e2a9ad5)

## 持久化 HAMT 映射 {#api-71f8533cef5632539abc}

源码：`src/stdlib/collections/maps/persistent-hamt.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-hamt.el#L1)

提供进制原生、不可变结构共享的哈希数组映射前缀树（HAMT）。
分支因子随目标 `dit_radix()` 自动选择，通过整数商与取余逐层抽取槽位索引。

## PersistentHamtEntry {#api-a5fbcb5ec836db649092}

源码：`src/stdlib/collections/maps/persistent-hamt.el:63` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-hamt.el#L63)

持久化 HAMT 映射中的不可变键值对条目。

```el-signature
export fn PersistentHamtEntry(key: type, value: type): type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

**参数**：key 键类型。

**参数**：value 值类型。

**返回值**：可实例化的条目类型。

### 示例：读取持久化映射条目

```el
let entry = PersistentHamtEntry<key: Text, value: Number>("ada", 98)
console.stdout.writeLine(entry.key)
console.stdout.writeLine(entry.value)
```

## PersistentHamt {#api-5a6565c82efb5d8e732c}

源码：`src/stdlib/collections/maps/persistent-hamt.el:90` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-hamt.el#L90)

创建以键和值类型参数化的进制原生持久化 HAMT 映射类型。
更新与删除仅路径复制从根到叶的受影响节点，原映射保持完全不可变。

```el-signature
@inferConstruction
export fn PersistentHamt(key: type, value: type): type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

**参数**：key 键类型，须满足映射的键相等与哈希合同；相等的键须有相同哈希。

**参数**：value 映射值类型。

**返回值**：可实例化的 PersistentHamt 类型。

### 示例：创建并不可变更新持久化映射

```el
let base = PersistentHamt<key: Text, value: Number>.empty()
let next = base.set("ada", 98)
console.stdout.writeLine(base.count)
console.stdout.writeLine((next.get("ada") ? 0))
```

## PersistentHamt.empty {#api-4c6af8e22cd9fe99481a}

源码：`src/stdlib/collections/maps/persistent-hamt.el:271` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-hamt.el#L271)

返回一个空的持久化 HAMT 映射实例。

```el-signature
static fn empty(): PersistentHamt<key: key, value: value>
```

**返回类型**：[`PersistentHamt`](persistent-hamt.md#api-5a6565c82efb5d8e732c)<key: [`key`](../../../types.md#api-57d4b0a1926f499a5794), value: [`value`](../../../types.md#api-964d755d3a2c1a93dc97)>

**返回值**：空的持久化映射。

### 示例：创建空持久化映射

```el
let map = PersistentHamt<key: Text, value: Number>.empty()
console.stdout.writeLine(map.isEmpty)
```

## PersistentHamt.count {#api-59e91b1a1292ff5abf57}

源码：`src/stdlib/collections/maps/persistent-hamt.el:284` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-hamt.el#L284)

返回当前映射中的键值对数量。

```el-signature
get count(): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

**返回值**：条目数量。

### 示例：查询持久化映射条目数量

```el
import { PersistentHamt } from "el:collections/maps/persistent-hamt.el"
let map = PersistentHamt<key: Text, value: Number>().set("ada", 98)
console.stdout.writeLine(map.count)
```

## PersistentHamt.isEmpty {#api-3a7b74e2beedad414735}

源码：`src/stdlib/collections/maps/persistent-hamt.el:295` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-hamt.el#L295)

返回当前映射是否为空。

```el-signature
get isEmpty(): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**返回值**：无任何条目时为真。

### 示例：检查映射是否为空

```el
import { PersistentHamt } from "el:collections/maps/persistent-hamt.el"
let map = PersistentHamt<key: Text, value: Number>()
console.stdout.writeLine(map.isEmpty)
```

## PersistentHamt.branchDigits {#api-e609419085101f82e163}

源码：`src/stdlib/collections/maps/persistent-hamt.el:306` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-hamt.el#L306)

返回按目标进制计算的每层分支数码宽度。

```el-signature
get branchDigits(): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

**返回值**：分支数码宽度。

### 示例：查询每层分支数码宽度

```el
import { PersistentHamt } from "el:collections/maps/persistent-hamt.el"
let map = PersistentHamt<key: Text, value: Number>()
console.stdout.writeLine(map.branchDigits)
```

## PersistentHamt.branchFactor {#api-6fefdb452c69378496fa}

源码：`src/stdlib/collections/maps/persistent-hamt.el:317` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-hamt.el#L317)

返回按目标进制计算的每层分支因子 `R^branchDigits`。

```el-signature
get branchFactor(): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

**返回值**：分支因子。

### 示例：查询每层分支因子

```el
import { PersistentHamt } from "el:collections/maps/persistent-hamt.el"
let map = PersistentHamt<key: Text, value: Number>()
console.stdout.writeLine(map.branchFactor)
```

## PersistentHamt.get {#api-4c33f57d4cb61ebabd0d}

源码：`src/stdlib/collections/maps/persistent-hamt.el:507` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-hamt.el#L507)

按键查找关联值，未找到时返回 `nil`。

```el-signature
fn get(k: key): value | nil_t
```

**返回类型**：[`value`](../../../types.md#api-964d755d3a2c1a93dc97) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

**参数**：k 要查找的键。

**返回值**：对应的值或 `nil`。

### 示例：按键读取值

```el
import { PersistentHamt } from "el:collections/maps/persistent-hamt.el"
let map = PersistentHamt<key: Text, value: Number>().set("ada", 98)
let score = map.get("ada")
```

## PersistentHamt.has {#api-ca6592afa5dceda42e28}

源码：`src/stdlib/collections/maps/persistent-hamt.el:523` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-hamt.el#L523)

检查给定键是否存在于映射中。

```el-signature
fn has(k: key): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：k 要检查的键。

**返回值**：存在时为真。

### 示例：检查键是否存在

```el
import { PersistentHamt } from "el:collections/maps/persistent-hamt.el"
let map = PersistentHamt<key: Text, value: Number>().set("ada", 98)
console.stdout.writeLine(map.has("ada"))
```

## PersistentHamt.set {#api-3d174c4ed6590af03bcf}

源码：`src/stdlib/collections/maps/persistent-hamt.el:539` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-hamt.el#L539)

返回包含新键值对或更新后键值对的新映射，原映射保持不变。

```el-signature
fn set(k: key, val: value): PersistentHamt<key: key, value: value>
```

**返回类型**：[`PersistentHamt`](persistent-hamt.md#api-5a6565c82efb5d8e732c)<key: [`key`](../../../types.md#api-57d4b0a1926f499a5794), value: [`value`](../../../types.md#api-964d755d3a2c1a93dc97)>

**参数**：k 要写入的键。

**参数**：val 要关联的值。

**返回值**：更新后的新持久化映射。

### 示例：不可变写入键值对

```el
import { PersistentHamt } from "el:collections/maps/persistent-hamt.el"
let base = PersistentHamt<key: Text, value: Number>()
let next = base.set("ada", 98)
console.stdout.writeLine(next.count)
```

## PersistentHamt.remove {#api-bec31518b75a89537d6f}

源码：`src/stdlib/collections/maps/persistent-hamt.el:558` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-hamt.el#L558)

返回移除给定键后的新映射；键不存在时直接返回当前映射，原映射保持不变。

```el-signature
fn remove(k: key): PersistentHamt<key: key, value: value>
```

**返回类型**：[`PersistentHamt`](persistent-hamt.md#api-5a6565c82efb5d8e732c)<key: [`key`](../../../types.md#api-57d4b0a1926f499a5794), value: [`value`](../../../types.md#api-964d755d3a2c1a93dc97)>

**参数**：k 要删除的键。

**返回值**：删除后的持久化映射。

### 示例：不可变删除键

```el
import { PersistentHamt } from "el:collections/maps/persistent-hamt.el"
let map = PersistentHamt<key: Text, value: Number>().set("ada", 98)
let after = map.remove("ada")
console.stdout.writeLine(after.isEmpty)
```

## PersistentHamt.forEach {#api-f88725641c4a9910feca}

源码：`src/stdlib/collections/maps/persistent-hamt.el:575` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-hamt.el#L575)

遍历映射中的每个键值对条目并调用回调函数。

```el-signature
fn forEach(visit)
```

**参数**：visit 接收 `PersistentHamtEntry` 的访问函数。

### 示例：遍历所有键值对

```el
import { PersistentHamt } from "el:collections/maps/persistent-hamt.el"
let map = PersistentHamt<key: Text, value: Number>().set("ada", 98)
map.forEach((entry) => console.stdout.writeLine(entry.key))
```

## PersistentHamt.entries {#api-7ee3a86993a94e2a9ad5}

源码：`src/stdlib/collections/maps/persistent-hamt.el:589` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-hamt.el#L589)

返回包含当前映射所有键值对条目的数组。

```el-signature
fn entries(): Entry[]
```

**返回类型**：[`Entry`](../../../types.md#api-0aebdf9e0347edc6389e)[]

**返回值**：条目数组。

### 示例：导出所有键值对条目

```el
import { PersistentHamt } from "el:collections/maps/persistent-hamt.el"
let map = PersistentHamt<key: Text, value: Number>().set("ada", 98)
let items = map.entries()
console.stdout.writeLine(items.count)
```
