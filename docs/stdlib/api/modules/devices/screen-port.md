# devices/screen-port.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/devices.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 屏幕会话的原生接口 {#api-af7af77c43375be6082c}

源码：`src/stdlib/devices/screen-port.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/devices/screen-port.el#L1)



## ScreenEvent {#api-1353c770b9d418041f13}

源码：`src/stdlib/devices/screen-port.el:13` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/devices/screen-port.el#L13)

端口报告屏幕活跃、不活跃、等待超时或事件流关闭。

```el-signature
export enum ScreenEvent
```

### 示例：保存一个屏幕状态事件

```el
import { ScreenEvent } from "el:devices/screen-port.el"
const event = ScreenEvent.Active
```

## ScreenPort {#api-02887708b39d188c7b8c}

源码：`src/stdlib/devices/screen-port.el:29` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/devices/screen-port.el#L29)

屏幕会话使用的事件与亮度端口。创建、读事件和关闭属于同一个调度活动。
写亮度可以从其他活动调用；调用方串行化写入和状态更新。
端口的 nextEvent 必须可取消。首次报告当前状态，之后逐一报告可观测的状态转换。

```el-signature
export @assign(mode: "shared") class ScreenPort
```

### 示例：构造立即报告关闭的测试端口

```el
import { ScreenEvent, ScreenPort } from "el:devices/screen-port.el"
import { TimeDiff } from "el:time/diff.el"
@assign(mode: "shared") class ClosedPort extends ScreenPort {
	constructor() { super<ScreenPort>(); init this }
	override fn nextEvent(timeout: TimeDiff | nil_t): ScreenEvent { return .Closed }
}
const port = ClosedPort()
```
