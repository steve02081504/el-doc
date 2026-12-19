# concurrency/promises.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/concurrency.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 异步结果 {#api-28d69e701d620c851328}

源码：`src/stdlib/concurrency/promises.el:2` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/promises.el#L2)

提供异步结果、任务启动和结果组合。

## spawn {#api-54380b40af09da4dcbfe}

源码：`src/stdlib/concurrency/promises.el:383` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/promises.el#L383)

提交无参数工作函数，返回代表其结果或异常的 Promise；可选参数指定调度上下文。

```el-signature
export fn spawn(work, scheduling: SchedulingContext | nil_t = nil)
```

### 示例：用法

```el
let result = spawn(fn() { return 72 })
let value = result.get()
```

## sleepAsync {#api-f1dcc9f5677e57bf0fa3}

源码：`src/stdlib/concurrency/promises.el:421` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/promises.el#L421)

返回单次私有等待的 Promise。最后一个句柄和订阅释放后，若无完成通知或清理义务，可撤回尚未到期的等待。

```el-signature
export fn sleepAsync(duration: TimeDiff)
```

### 示例：创建一秒后完成的等待

```el
import { sleepAsync } from "el:concurrency/promises.el"
import { TimeDiff } from "el:time/diff.el"
let pending = sleepAsync(1s)
```

## keep {#api-33a12d5b6575a3da02e9}

源码：`src/stdlib/concurrency/promises.el:489` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/promises.el#L489)

把已有的 Promise 包装为组合输入。组合停止等待时保留原任务，调用者仍可通过原 Promise 取得结果。

```el-signature
export fn keep(promise)
```

**返回类型**：CombinationInput

### 示例：用法

```el
let job = spawn(fn() { return 42 })
let values = all(@[keep(job)]).get()
```

## all {#api-e49ec99da7f01ad520e4}

源码：`src/stdlib/concurrency/promises.el:650` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/promises.el#L650)

组合显式授权的输入，成功时按输入顺序返回结果数组。

```el-signature
export fn all(inputs)
```

### 示例：用法

```el
let first = spawn(fn() { return 1 })
let second = spawn(fn() { return 2 })
let values = all(@[keep(first), keep(second)]).get()
```
