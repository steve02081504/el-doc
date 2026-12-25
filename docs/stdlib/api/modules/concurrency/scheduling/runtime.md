# concurrency/scheduling/runtime.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/concurrency.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 任务调度运行时 {#api-edc5c87a1adc906ce5fd}

源码：`src/stdlib/concurrency/scheduling/runtime.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/runtime.el#L1)

管理任务提交、取消及后代任务的生命周期。

## ActivityOwner {#api-0aeed0c5e2867bb52c6f}

源码：`src/stdlib/concurrency/scheduling/runtime.el:1366` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/runtime.el#L1366)

为调度任务及其后代提供显式所有权。通过 `run` 中启动的任务加入所有者，即使启动它们的任务已退出，也能统一等待或取消。

```el-signature
export @assign(mode: "shared") class ActivityOwner
```

### 示例：等待所有者中的工作完成

```el
import { ActivityOwner } from "el:concurrency/scheduling/runtime.el"
let owner = ActivityOwner()
let result = owner.run(fn() { return spawn(fn() { return 8 * 9 }) })
owner.wait()
console.stdout.writeLine(result.get())
```

```text
72
```

## yieldTask {#api-c54e4bf29860a90577e7}

源码：`src/stdlib/concurrency/scheduling/runtime.el:1740` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/runtime.el#L1740)

让当前活动排到所属执行线程的就绪队列末尾，并在交接前后检查取消。

```el-signature
export fn yieldTask()
```

### 示例：在活动的两段工作之间让出执行线程

```el
import { async, yieldTask } from "el:concurrency/index.el"
let work = async {
	let partial = 8 * 9
	yieldTask()
	return partial + 1
}
console.stdout.writeLine(work.get())
```
