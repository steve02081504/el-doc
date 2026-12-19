# concurrency/scheduling/work-stealing-deque.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/concurrency.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [WorkStealingDeque.push](#api-2f16852b2b4a7acefdf8)
- [WorkStealingDeque.pop](#api-106b6708f29d000b4c2f)
- [WorkStealingDeque.steal](#api-6ebe78ed8599b8064c69)
- [WorkStealingDeque.stealBatch](#api-86b120f18b69f061a730)
- [WorkStealingDeque.count](#api-015caa770e6e17fb427e)
- [WorkStealingDeque.isEmpty](#api-0d1e044fc16c549acdd8)
- [WorkStealingDeque.capacity](#api-2eb1deeab754045f1c9a)
- [WorkStealingDeque.close](#api-e3f3445a596c8a29d2bf)
- [WorkStealingPool.workerCount](#api-518c25406b7e291636bc)
- [WorkStealingPool.push](#api-83a6035048c68e789391)
- [WorkStealingPool.pop](#api-c2d8766d37d302eb8aa2)
- [WorkStealingPool.stealFor](#api-8e768ec5c42b71aab153)
- [WorkStealingPool.nextTask](#api-88f2c9b387fbf6b16751)
- [WorkStealingPool.totalCount](#api-32bfd24bfdd7a6dc53d5)
- [WorkStealingPool.close](#api-063ab8c44f60b2bc5ddb)

## Chase-Lev 风格工作窃取双端队列 {#api-7c26d14cb0ae47f18f91}

源码：`src/stdlib/concurrency/scheduling/work-stealing-deque.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/work-stealing-deque.el#L1)

提供基于动态环形缓冲区与原生互斥锁的工作窃取双端队列及多工作线程窃取池。

## WorkStealingDeque {#api-5c0375f21d7b6f27b10e}

源码：`src/stdlib/concurrency/scheduling/work-stealing-deque.el:31` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/work-stealing-deque.el#L31)

Chase-Lev 风格工作窃取双端队列类型工厂。
所有者在底部以 LIFO 顺序执行 `push` / `pop` 以提升缓存局部性，窃取者在顶部以 FIFO 顺序执行 `steal` / `stealBatch` 以降低竞争。
内部使用 2 倍扩容环形缓冲区并由 `NativeMutex` 保护并发边界；调用 `close()` 可显式释放原生锁资源。

```el-signature
export fn WorkStealingDeque(element: type): type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

### 示例：创建队列并执行推入、弹出与窃取

```el
import { WorkStealingDeque } from "el:concurrency/scheduling/work-stealing-deque.el"
let deque = WorkStealingDeque<element: Number>(8)
deque.push(1)
deque.push(2)
let stolen = deque.steal()
let local = deque.pop()
deque.close()
```

## WorkStealingDeque.push {#api-2f16852b2b4a7acefdf8}

源码：`src/stdlib/concurrency/scheduling/work-stealing-deque.el:69` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/work-stealing-deque.el#L69)

所有者在队列底部压入一个元素；缓冲区满时自动按 2 倍扩容并重排。

```el-signature
fn push(item: element)
```

### 示例：压入任务元素

```el
import { WorkStealingDeque } from "el:concurrency/scheduling/work-stealing-deque.el"
let deque = WorkStealingDeque<element: Number>(4)
deque.push(10)
deque.close()
```

## WorkStealingDeque.pop {#api-106b6708f29d000b4c2f}

源码：`src/stdlib/concurrency/scheduling/work-stealing-deque.el:92` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/work-stealing-deque.el#L92)

所有者从队列底部弹出最近压入的元素（LIFO）；队列为空时返回 `nil`。

```el-signature
fn pop(): element | nil_t
```

**返回类型**：[`element`](../../../types.md#api-cbbd43d8626bed985fbd) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：从底部弹出最近任务

```el
import { WorkStealingDeque } from "el:concurrency/scheduling/work-stealing-deque.el"
let deque = WorkStealingDeque<element: Number>(4)
deque.push(1)
deque.push(2)
let last = deque.pop()
deque.close()
```

## WorkStealingDeque.steal {#api-6ebe78ed8599b8064c69}

源码：`src/stdlib/concurrency/scheduling/work-stealing-deque.el:117` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/work-stealing-deque.el#L117)

窃取者从队列顶部窃取最早压入的元素（FIFO）；队列为空时返回 `nil`。

```el-signature
fn steal(): element | nil_t
```

**返回类型**：[`element`](../../../types.md#api-cbbd43d8626bed985fbd) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：从顶部窃取最早任务

```el
import { WorkStealingDeque } from "el:concurrency/scheduling/work-stealing-deque.el"
let deque = WorkStealingDeque<element: Number>(4)
deque.push(1)
deque.push(2)
let first = deque.steal()
deque.close()
```

## WorkStealingDeque.stealBatch {#api-86b120f18b69f061a730}

源码：`src/stdlib/concurrency/scheduling/work-stealing-deque.el:145` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/work-stealing-deque.el#L145)

窃取者从队列顶部批量窃取元素，数量不超过当前队列一半（单元素队列可窃取 1 个）与 `maxCount` 的较小值。
`maxCount` 不是正有限整数时抛出 `RangeError`。

```el-signature
fn stealBatch(maxCount: Number): element[]
```

**返回类型**：[`element`](../../../types.md#api-cbbd43d8626bed985fbd)[]

### 示例：批量窃取任务

```el
import { WorkStealingDeque } from "el:concurrency/scheduling/work-stealing-deque.el"
let deque = WorkStealingDeque<element: Number>(8)
deque.push(1)
deque.push(2)
deque.push(3)
deque.push(4)
let batch = deque.stealBatch(2)
deque.close()
```

## WorkStealingDeque.count {#api-015caa770e6e17fb427e}

源码：`src/stdlib/concurrency/scheduling/work-stealing-deque.el:178` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/work-stealing-deque.el#L178)

返回当前队列中的元素数量。

```el-signature
get count(): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：查询队列元素数量

```el
import { WorkStealingDeque } from "el:concurrency/scheduling/work-stealing-deque.el"
let deque = WorkStealingDeque<element: Number>(4)
deque.push(1)
let n = deque.count
deque.close()
```

## WorkStealingDeque.isEmpty {#api-0d1e044fc16c549acdd8}

源码：`src/stdlib/concurrency/scheduling/work-stealing-deque.el:196` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/work-stealing-deque.el#L196)

返回当前队列是否为空。

```el-signature
get isEmpty(): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

### 示例：检查队列是否为空

```el
import { WorkStealingDeque } from "el:concurrency/scheduling/work-stealing-deque.el"
let deque = WorkStealingDeque<element: Number>(4)
let empty = deque.isEmpty
deque.close()
```

## WorkStealingDeque.capacity {#api-2eb1deeab754045f1c9a}

源码：`src/stdlib/concurrency/scheduling/work-stealing-deque.el:214` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/work-stealing-deque.el#L214)

返回当前底层环形缓冲区的容量。

```el-signature
get capacity(): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：读取底层缓冲区容量

```el
import { WorkStealingDeque } from "el:concurrency/scheduling/work-stealing-deque.el"
let deque = WorkStealingDeque<element: Number>(8)
let cap = deque.capacity
deque.close()
```

## WorkStealingDeque.close {#api-e3f3445a596c8a29d2bf}

源码：`src/stdlib/concurrency/scheduling/work-stealing-deque.el:231` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/work-stealing-deque.el#L231)

清空缓冲引用并释放内部 `NativeMutex` 资源；重复调用安全。

```el-signature
fn close()
```

### 示例：关闭队列并释放锁资源

```el
import { WorkStealingDeque } from "el:concurrency/scheduling/work-stealing-deque.el"
let deque = WorkStealingDeque<element: Number>(4)
deque.close()
```

## WorkStealingPool {#api-087b4533ea240f56928d}

源码：`src/stdlib/concurrency/scheduling/work-stealing-deque.el:256` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/work-stealing-deque.el#L256)

管理多个工作线程本地 `WorkStealingDeque` 的工作窃取池类型工厂。
每个工作线程优先从本地队列 `pop`（LIFO），本地为空时按轮询顺序从其他工作线程队列顶部窃取任务（FIFO）。

```el-signature
export fn WorkStealingPool(element: type): type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

### 示例：创建双工作线程窃取池

```el
import { WorkStealingPool } from "el:concurrency/scheduling/work-stealing-deque.el"
let pool = WorkStealingPool<element: Number>(2)
pool.push(0, 10)
pool.push(0, 20)
let task = pool.nextTask(1)
pool.close()
```

## WorkStealingPool.workerCount {#api-518c25406b7e291636bc}

源码：`src/stdlib/concurrency/scheduling/work-stealing-deque.el:283` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/work-stealing-deque.el#L283)

返回池中的工作线程队列数量。

```el-signature
get workerCount(): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：查询工作线程队列数量

```el
import { WorkStealingPool } from "el:concurrency/scheduling/work-stealing-deque.el"
let pool = WorkStealingPool<element: Number>(2)
let workers = pool.workerCount
pool.close()
```

## WorkStealingPool.push {#api-83a6035048c68e789391}

源码：`src/stdlib/concurrency/scheduling/work-stealing-deque.el:294` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/work-stealing-deque.el#L294)

向指定工作线程的本地队列底部压入任务。

```el-signature
fn push(workerIndex: Number, item: element)
```

### 示例：向指定工作线程压入任务

```el
import { WorkStealingPool } from "el:concurrency/scheduling/work-stealing-deque.el"
let pool = WorkStealingPool<element: Number>(2)
pool.push(0, 42)
pool.close()
```

## WorkStealingPool.pop {#api-c2d8766d37d302eb8aa2}

源码：`src/stdlib/concurrency/scheduling/work-stealing-deque.el:310` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/work-stealing-deque.el#L310)

从指定工作线程的本地队列底部弹出任务；为空时返回 `nil`。

```el-signature
fn pop(workerIndex: Number): element | nil_t
```

**返回类型**：[`element`](../../../types.md#api-cf4ae9ef04ce248db0e5) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：从本地队列弹出任务

```el
import { WorkStealingPool } from "el:concurrency/scheduling/work-stealing-deque.el"
let pool = WorkStealingPool<element: Number>(2)
pool.push(0, 42)
let item = pool.pop(0)
pool.close()
```

## WorkStealingPool.stealFor {#api-8e768ec5c42b71aab153}

源码：`src/stdlib/concurrency/scheduling/work-stealing-deque.el:326` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/work-stealing-deque.el#L326)

为指定工作线程轮询扫描其他工作线程队列并从顶部窃取一个任务；全部为空时返回 `nil`。

```el-signature
fn stealFor(workerIndex: Number): element | nil_t
```

**返回类型**：[`element`](../../../types.md#api-cf4ae9ef04ce248db0e5) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：为空闲工作线程窃取任务

```el
import { WorkStealingPool } from "el:concurrency/scheduling/work-stealing-deque.el"
let pool = WorkStealingPool<element: Number>(2)
pool.push(0, 10)
let stolen = pool.stealFor(1)
pool.close()
```

## WorkStealingPool.nextTask {#api-88f2c9b387fbf6b16751}

源码：`src/stdlib/concurrency/scheduling/work-stealing-deque.el:355` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/work-stealing-deque.el#L355)

优先从指定工作线程的本地队列弹出任务；本地为空时尝试从其他队列窃取。

```el-signature
fn nextTask(workerIndex: Number): element | nil_t
```

**返回类型**：[`element`](../../../types.md#api-cf4ae9ef04ce248db0e5) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：获取下一个可执行任务

```el
import { WorkStealingPool } from "el:concurrency/scheduling/work-stealing-deque.el"
let pool = WorkStealingPool<element: Number>(2)
pool.push(0, 10)
let task = pool.nextTask(1)
pool.close()
```

## WorkStealingPool.totalCount {#api-32bfd24bfdd7a6dc53d5}

源码：`src/stdlib/concurrency/scheduling/work-stealing-deque.el:374` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/work-stealing-deque.el#L374)

返回池中所有工作线程队列当前任务总数快照。

```el-signature
get totalCount(): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：查询池内任务总数

```el
import { WorkStealingPool } from "el:concurrency/scheduling/work-stealing-deque.el"
let pool = WorkStealingPool<element: Number>(2)
pool.push(0, 10)
pool.push(1, 20)
let total = pool.totalCount
pool.close()
```

## WorkStealingPool.close {#api-063ab8c44f60b2bc5ddb}

源码：`src/stdlib/concurrency/scheduling/work-stealing-deque.el:389` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/work-stealing-deque.el#L389)

关闭并释放池内所有队列的原生锁资源；重复调用安全。

```el-signature
fn close()
```

### 示例：关闭工作窃取池

```el
import { WorkStealingPool } from "el:concurrency/scheduling/work-stealing-deque.el"
let pool = WorkStealingPool<element: Number>(2)
pool.close()
```
