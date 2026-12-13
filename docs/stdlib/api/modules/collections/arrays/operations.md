# collections/arrays/operations.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 数组操作 {#api-0bf83efb11c5d50a2109}

源码：`src/stdlib/collections/arrays/operations.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L1)

对序列执行查询、变换和排序。

## any {#api-1fff05563d7e913b33e0}

源码：`src/stdlib/collections/arrays/operations.el:30` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L30)

判断序列中是否有元素满足谓词。

```el-signature
@optimize(using: optimize_array, data: @{ stage: "any", receiver: "argument" })
export fn any(values, predicate = => it): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：values 被检查的可迭代值。

**参数**：predicate 可省略的条件函数；省略时按元素本身的普通条件行为判断。

### 示例：检查是否存在正数

```el
import { any } from "el:collections/arrays/operations.el"
any(@[-2, 0, 5], => it > 0)
```
预期结果：真。

**返回值**：Bool；空来源返回 f。

### 示例：直接归约生成式的条件值

```el
import { any } from "el:collections/arrays/operations.el"
let result = any(a == b for let a in ..2 for let b in ..2) // t
```

## none {#api-1e145e1a1577e85ae421}

源码：`src/stdlib/collections/arrays/operations.el:47` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L47)

判断序列中没有元素满足谓词。

```el-signature
@optimize(using: optimize_array, data: @{ stage: "none", receiver: "argument" })
export fn none(values, predicate = => it): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：values 被检查的可迭代值。

**参数**：predicate 可省略的条件函数；省略时按元素本身的普通条件行为判断。

### 示例：检查是否没有负数

```el
import { none } from "el:collections/arrays/operations.el"
none(@[1, 2, 3], => it < 0)
```
预期结果：真。

**返回值**：Bool；空来源返回 t。

## all {#api-aac2646339bc62f9f5a9}

源码：`src/stdlib/collections/arrays/operations.el:68` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L68)

判断所有元素是否满足谓词；遇到首个不满足项时停止。

```el-signature
@optimize(using: optimize_array, data: @{ stage: "all", receiver: "argument" })
export fn all(values, predicate = => it): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

**参数**：values 被检查的可迭代值。

**参数**：predicate 可省略的条件函数；省略时按元素本身的普通条件行为判断。

### 示例：检查序列中的每个值

```el
import { all } from "el:collections/arrays/operations.el"
all(@[1, 2, 3], => it > 0)
```
预期结果：真。

**返回值**：Bool；空来源返回 t。

### 示例：直接归约生成式的条件值

```el
import { all } from "el:collections/arrays/operations.el"
let result = all(a == b for let a in ..2 for let b in ..2) // f
```

## concat {#api-719bd5f02346e2576f74}

源码：`src/stdlib/collections/arrays/operations.el:85` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L85)

依次把两个序列的元素复制到新数组。

```el-signature
export fn concat(left, right)
```

**返回类型**：Array

**参数**：left 结果前段的序列。

**参数**：right 接在前段之后的序列。

### 示例：拼接两个数组

```el
import { concat } from "el:collections/arrays/operations.el"
concat(@[1, 2], @[3])
```
预期结果：[1, 2, 3]。

**返回值**：新数组。

## sorted {#api-6e3ba81e5d651be3b8d2}

源码：`src/stdlib/collections/arrays/operations.el:101` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L101)

对输入副本排序并返回排序结果，输入保持不变。

```el-signature
@optimize(using: optimize_sort, data: @{ receiver: "argument", independent: t, workspace: stable_memory_sort, workspaceSample: @[0], copy: copy_sort_input, dispatch: automatic_sort_with, pass: insertion_pass, tail: insertion_tail, ascending: ascending, merge: merge_sort, adaptive: adaptive_number_sort, insertion: insertion_sort, bucket: bounded_number_sort })
export fn sorted(values, less = (left, right) => left < right, strategy = nil)
```

**参数**：values 支持迭代且其副本可排序。

**参数**：less 当左值应排在右值之前时返回真。

**参数**：strategy 显式策略使用独立内存工作区。省略时按数组能力选择稳定排序。

**返回值**：排序后的独立序列，已有输入保持不变。

### 示例：排序数组副本

```el
import { sorted } from "el:collections/arrays/operations.el"
sorted(@[3, 1, 2])
```
预期结果：[1, 2, 3]。

## sortedBy {#api-d399127a79081b331b88}

源码：`src/stdlib/collections/arrays/operations.el:121` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/operations.el#L121)

先浅复制全部元素，再按来源顺序为每个槽调用一次 key，稳定地按缓存键升序排列。

```el-signature
export fn sortedBy(values, key)
```

**参数**：values 可迭代的输入序列。

**参数**：key 接收元素并返回可用 < 比较的键。

**返回值**：排序后的独立数组。

**失败与异常**：复制、提取键、比较或结果构造失败时传播异常。

### 示例：按除以二的余数稳定排序

```el
import { sortedBy } from "el:collections/arrays/operations.el"
console.stdout.writeLine(sortedBy(@[4, 1, 3, 2], value => value % 2).join(", "))
```
```text
4, 2, 1, 3
```
