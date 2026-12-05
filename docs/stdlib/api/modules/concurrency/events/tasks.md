# concurrency/events/tasks.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/concurrency.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 事件线程任务集成 {#api-984c90fca09ce3a3f1fa}

源码：`src/stdlib/concurrency/events/tasks.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/events/tasks.el#L1)



## EventTasks {#api-9436b9b08b10a02b7fce}

源码：`src/stdlib/concurrency/events/tasks.el:24` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/events/tasks.el#L24)

在任务池中执行作业，并把完成通知投递到事件线程。

```el-signature
export @assign(mode: "shared") class EventTasks
```

### 示例：通过调用方提供的事件任务队列处理作业结果

```el
// @external taskDispatcher: EventTasks
import { EventTasks } from "el:concurrency/events/tasks.el"
taskDispatcher.submitResult(fn() { return "已完成" },
	fn(result: any, failed: Bool) { if (!failed) console.stdout.writeLine(result) })
```
