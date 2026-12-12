# concurrency/scheduling/plans.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/concurrency.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 定时任务描述 {#api-8a9c9384497edadab310}

源码：`src/stdlib/concurrency/scheduling/plans.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/plans.el#L1)

构造与提交分离，以便事件源选择任务拥有者。

## SchedulePlan {#api-f462302d675edaae8bc3}

源码：`src/stdlib/concurrency/scheduling/plans.el:17` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/plans.el#L17)

可复用的定时任务描述；构造时不创建计时器或注册任务。
每次运行是独立实例，属于发起运行的活动。

```el-signature
export @assign(mode: "shared") @readonly(fields: t) @discardable class SchedulePlan
```

### 示例：构造一次性任务描述

```el
import { SchedulePlan } from "el:concurrency/"
const plan = SchedulePlan(10s, f, () => console.stdout.writeLine("ready"))
```

## after {#api-7f2ab86b606567987bbf}

源码：`src/stdlib/concurrency/scheduling/plans.el:56` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/plans.el#L56)

描述一次延迟动作。将描述作为参数传入时，由接收方决定何时在哪个活动运行。

```el-signature
export fn after(delay: TimeDiff, action: fn()): SchedulePlan
```

**返回类型**：[`SchedulePlan`](plans.md#api-f462302d675edaae8bc3)

### 示例：交给默认调度器

```el
after(10s, () => console.log.value("ready"))
```

## every {#api-ac666f916b8a89c6533b}

源码：`src/stdlib/concurrency/scheduling/plans.el:64` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/concurrency/scheduling/plans.el#L64)

描述周期动作，首次执行发生在首个周期之后。每周期串行运行，不补跑错过的周期。

```el-signature
export fn every(period: TimeDiff, action: fn()): SchedulePlan
```

**返回类型**：[`SchedulePlan`](plans.md#api-f462302d675edaae8bc3)

### 示例：保存描述

```el
const plan = every(30min, () => console.log.value("tick"))
```
