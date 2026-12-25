# collections/maps/persistent-hamt.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [PersistentHamt.empty](#api-4c6af8e22cd9fe99481a)
- [PersistentHamt.count](#api-59e91b1a1292ff5abf57)
- [PersistentHamt.branchDigits](#api-e609419085101f82e163)
- [PersistentHamt.branchFactor](#api-6fefdb452c69378496fa)
- [PersistentHamt.with](#api-9d4318d8ed254cbe355d)
- [PersistentHamt.without](#api-0f7838bfb12e25763b43)

## 持久化 HAMT 映射 {#api-71f8533cef5632539abc}

源码：`src/stdlib/collections/maps/persistent-hamt.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-hamt.el#L1)

提供进制原生、不可变结构共享的哈希数组映射前缀树（HAMT）。
分支因子随目标 `dit_radix()` 自动选择，通过整数商与取余逐层抽取槽位索引。

## PersistentHamtEntry {#api-a5fbcb5ec836db649092}

源码：`src/stdlib/collections/maps/persistent-hamt.el:65` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-hamt.el#L65)

持久化 HAMT 映射中的不可变键值对条目。

```el-signature
export fn PersistentHamtEntry<key: type, value: type>: type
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

源码：`src/stdlib/collections/maps/persistent-hamt.el:81` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-hamt.el#L81)

创建以键和值类型参数化的进制原生持久化 HAMT 映射类型。
更新与删除仅路径复制从根到叶的受影响节点，原映射保持完全不可变。

```el-signature
@inferConstruction
export fn PersistentHamt<key: type, value: type>: type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

**参数**：key 键类型，须满足映射的键相等与哈希合同；相等的键须有相同哈希。

**参数**：value 映射值类型。

**返回值**：可实例化的 PersistentHamt 类型。

### 示例：创建并不可变更新持久化映射

```el
let base = PersistentHamt<key: Text, value: Number>.empty()
let next = base.with("ada", 98)
console.stdout.writeLine(base.count)
console.stdout.writeLine((next.get("ada") ? 0))
```

## PersistentHamt.empty {#api-4c6af8e22cd9fe99481a}

源码：`src/stdlib/collections/maps/persistent-hamt.el:266` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-hamt.el#L266)

返回一个空的持久化 HAMT 映射实例。

```el-signature
static fn empty(): PersistentHamt<key: key, value: value>
```

**返回类型**：[`PersistentHamt`](persistent-hamt.md#api-5a6565c82efb5d8e732c)<key: `key`, value: `value`>

未解析：`key`、`value`

**返回值**：空的持久化映射。

### 示例：创建空持久化映射

```el
let map = PersistentHamt<key: Text, value: Number>.empty()
console.stdout.writeLine(map.isEmpty)
```

## PersistentHamt.count {#api-59e91b1a1292ff5abf57}

源码：`src/stdlib/collections/maps/persistent-hamt.el:278` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-hamt.el#L278)

返回当前映射中的键值对数量。

```el-signature
override get count(): NativeStorageSize
```

**返回类型**：[`NativeStorageSize`](../../../types.md#api-5cf6bd5ee78fdce6d0c6)

**返回值**：条目数量。

### 示例：查询持久化映射条目数量

```el
import { PersistentHamt } from "el:collections/maps/persistent-hamt.el"
let map = PersistentHamt<key: Text, value: Number>().with("ada", 98)
console.stdout.writeLine(map.count)
```

## PersistentHamt.branchDigits {#api-e609419085101f82e163}

源码：`src/stdlib/collections/maps/persistent-hamt.el:288` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-hamt.el#L288)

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

源码：`src/stdlib/collections/maps/persistent-hamt.el:298` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-hamt.el#L298)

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

## PersistentHamt.with {#api-9d4318d8ed254cbe355d}

源码：`src/stdlib/collections/maps/persistent-hamt.el:504` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-hamt.el#L504)

返回包含新键值对或更新后键值对的新映射，原映射保持不变。

```el-signature
fn with(k: key, val: value): PersistentHamt<key: key, value: value>
```

**返回类型**：[`PersistentHamt`](persistent-hamt.md#api-5a6565c82efb5d8e732c)<key: `key`, value: `value`>

未解析：`key`、`value`

**参数**：k 要写入的键。

**参数**：val 要关联的值。

**返回值**：更新后的新持久化映射。

### 示例：不可变写入键值对

```el
import { PersistentHamt } from "el:collections/maps/persistent-hamt.el"
let base = PersistentHamt<key: Text, value: Number>()
let next = base.with("ada", 98)
console.stdout.writeLine(next.count)
```

## PersistentHamt.without {#api-0f7838bfb12e25763b43}

源码：`src/stdlib/collections/maps/persistent-hamt.el:522` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/maps/persistent-hamt.el#L522)

返回移除给定键后的新映射；键不存在时直接返回当前映射，原映射保持不变。

```el-signature
fn without(k: key): PersistentHamt<key: key, value: value>
```

**返回类型**：[`PersistentHamt`](persistent-hamt.md#api-5a6565c82efb5d8e732c)<key: `key`, value: `value`>

未解析：`key`、`value`

**参数**：k 要删除的键。

**返回值**：删除后的持久化映射。

### 示例：不可变删除键

```el
import { PersistentHamt } from "el:collections/maps/persistent-hamt.el"
let map = PersistentHamt<key: Text, value: Number>().with("ada", 98)
let after = map.without("ada")
console.stdout.writeLine(after.isEmpty)
```
