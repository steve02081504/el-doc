# queries/incremental.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/queries.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [IncrementalRuntime.revision](#api-052a9de5e3f358f317ba)
- [IncrementalRuntime.stats](#api-b6b3c9cafe09964930b2)
- [IncrementalRuntime.invalidateAll](#api-798a2e63c905895c053e)
- [IncrementalRuntime.setInput](#api-bbcf4bba6a6727080ae3)
- [IncrementalRuntime.hasInput](#api-3d5f1425922c9b6a2f57)
- [IncrementalRuntime.readInput](#api-1d7db6e9700235331201)
- [IncrementalRuntime.defineQuery](#api-89b1de5b273798b923e0)
- [IncrementalRuntime.query](#api-6280133c48b467dac770)

## 按需增量计算 {#api-25f7091b3e4ef540d533}

源码：`src/stdlib/queries/incremental.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/queries/incremental.el#L1)

提供 Salsa 式按需增量计算依赖图、版本化缓存校验与早停（Early Cutoff）机制。

## IncrementalStats {#api-428fc62eaf985eff6420}

源码：`src/stdlib/queries/incremental.el:80` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/queries/incremental.el#L80)

增量计算运行时的统计快照，记录当前版本号、重算次数、缓存命中次数和早停次数。

```el-signature
export @assign(mode: "copy") class IncrementalStats
```

### 示例：读取运行时统计

```el
import { IncrementalRuntime } from "el:queries/incremental.el"
let rt = IncrementalRuntime()
let snap = rt.stats()
console.stdout.writeLine(snap.revision)
```

## IncrementalRuntime {#api-0ad5d189000d0f497d73}

源码：`src/stdlib/queries/incremental.el:111` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/queries/incremental.el#L111)

按需增量计算运行时，维护输入表、派生查询缓存、自动依赖追踪、循环检测与早停优化。

```el-signature
export @assign(mode: "shared") class IncrementalRuntime
```

### 示例：定义并执行派生查询

```el
import { IncrementalRuntime } from "el:queries/incremental.el"
let rt = IncrementalRuntime()
rt.setInput("x", 10)
rt.defineQuery("double", (runtime, key) => runtime.readInput(key) * 2)
console.stdout.writeLine(rt.query("double", "x"))
```

## IncrementalRuntime.revision {#api-052a9de5e3f358f317ba}

源码：`src/stdlib/queries/incremental.el:130` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/queries/incremental.el#L130)

返回当前单调递增的版本号（初始为 1）。

```el-signature
get revision(): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：读取当前版本号

```el
import { IncrementalRuntime } from "el:queries/incremental.el"
let rt = IncrementalRuntime()
let rev = rt.revision
```

## IncrementalRuntime.stats {#api-b6b3c9cafe09964930b2}

源码：`src/stdlib/queries/incremental.el:140` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/queries/incremental.el#L140)

返回当前运行时的统计快照。

```el-signature
fn stats(): IncrementalStats
```

**返回类型**：[`IncrementalStats`](incremental.md#api-428fc62eaf985eff6420)

### 示例：读取运行时统计快照

```el
import { IncrementalRuntime } from "el:queries/incremental.el"
let rt = IncrementalRuntime()
let snap = rt.stats()
```

## IncrementalRuntime.invalidateAll {#api-798a2e63c905895c053e}

源码：`src/stdlib/queries/incremental.el:152` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/queries/incremental.el#L152)

递增版本号，强制后续查询重新校验其依赖链。

```el-signature
fn invalidateAll()
```

### 示例：触发全量依赖重校验

```el
import { IncrementalRuntime } from "el:queries/incremental.el"
let rt = IncrementalRuntime()
rt.invalidateAll()
```

## IncrementalRuntime.setInput {#api-bbcf4bba6a6727080ae3}

源码：`src/stdlib/queries/incremental.el:167` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/queries/incremental.el#L167)

设置或更新输入值。若旧值存在且相等则不推进版本号；否则递增版本号并更新变更记录。

```el-signature
fn setInput(key: Text, value: any, equalFn: (fn(any, any): Bool) | nil_t = nil)
```

**参数**：key 输入键。

**参数**：value 新的输入值。

**参数**：equalFn 可选的自定义相等比较函数；为 nil 时使用默认 `==`。

### 示例：设置输入键值

```el
import { IncrementalRuntime } from "el:queries/incremental.el"
let rt = IncrementalRuntime()
rt.setInput("count", 42)
```

## IncrementalRuntime.hasInput {#api-3d5f1425922c9b6a2f57}

源码：`src/stdlib/queries/incremental.el:191` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/queries/incremental.el#L191)

判断指定输入键是否存在。

```el-signature
fn hasInput(key: Text): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

**参数**：key 输入键。

**返回值**：存在时返回 t，否则返回 f。

### 示例：检查输入键是否存在

```el
import { IncrementalRuntime } from "el:queries/incremental.el"
let rt = IncrementalRuntime()
rt.setInput("count", 1)
let exists = rt.hasInput("count")
```

## IncrementalRuntime.readInput {#api-1d7db6e9700235331201}

源码：`src/stdlib/queries/incremental.el:206` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/queries/incremental.el#L206)

读取指定输入键的值；若当前处于派生查询计算中，自动登记对该输入键的依赖。

```el-signature
fn readInput(key: Text): any
```

**返回类型**：[`any`](../../../../reference/language/types.md)

**参数**：key 输入键。

**返回值**：输入值。

### 示例：读取已设置的输入值

```el
import { IncrementalRuntime } from "el:queries/incremental.el"
let rt = IncrementalRuntime()
rt.setInput("count", 10)
let value = rt.readInput("count")
```

## IncrementalRuntime.defineQuery {#api-89b1de5b273798b923e0}

源码：`src/stdlib/queries/incremental.el:224` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/queries/incremental.el#L224)

注册命名派生查询及其计算函数与可选相等比较函数。

```el-signature
fn defineQuery(name: Text, compute: fn(IncrementalRuntime, Text): any, equalFn: (fn(any, any): Bool) | nil_t = nil)
```

**参数**：name 查询名称。

**参数**：compute 接收运行时与查询键并返回结果的计算函数。

**参数**：equalFn 可选的自定义结果相等比较函数；为 nil 时使用默认 `==`。

### 示例：注册命名派生查询

```el
import { IncrementalRuntime } from "el:queries/incremental.el"
let rt = IncrementalRuntime()
rt.defineQuery("double", (runtime, key) => runtime.readInput(key) * 2)
```

## IncrementalRuntime.query {#api-6280133c48b467dac770}

源码：`src/stdlib/queries/incremental.el:242` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/queries/incremental.el#L242)

按需执行或复用命名派生查询，自动处理循环依赖检测、依赖校验、早停与父级依赖登记。

```el-signature
fn query(name: Text, key: Text): any
```

**返回类型**：[`any`](../../../../reference/language/types.md)

**参数**：name 查询名称。

**参数**：key 查询键。

**返回值**：查询结果值。

### 示例：执行派生查询并复用缓存

```el
import { IncrementalRuntime } from "el:queries/incremental.el"
let rt = IncrementalRuntime()
rt.setInput("x", 5)
rt.defineQuery("double", (runtime, key) => runtime.readInput(key) * 2)
let result = rt.query("double", "x")
```
