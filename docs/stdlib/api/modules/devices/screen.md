# devices/screen.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/devices.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 屏幕会话 {#api-03f6a2f1a2646887a54c}

源码：`src/stdlib/devices/screen.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/devices/screen.el#L1)

管理屏幕状态、独立定时规则及退役。

## ScreenSession {#api-04f2bbbf025e4606f6c2}

源码：`src/stdlib/devices/screen.el:225` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/devices/screen.el#L225)

绑定一条原生事件通道及其调度活动。应用通常通过默认的 screen 使用当前会话。

```el-signature
export @assign(mode: "shared") class ScreenSession
```

### 示例：为调用方提供的端口工厂建立会话

```el
import { ScreenSession } from "el:devices/screen.el"
import { ScreenPort } from "el:devices/screen-port.el"
fn readActive(openPort: fn(): ScreenPort): Bool {
	const session = ScreenSession(openPort)
	try { return session.active } finally { session.close() }
}
```

## screen {#api-cc5dbf7d6953effb8fbc}

源码：`src/stdlib/devices/screen.el:274` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/devices/screen.el#L274)

当前应用的默认屏幕入口。读取此值不访问屏幕，调用会话操作时才连接原生端口。

```el-signature
export lazy const screen = CurrentScreen()
```

**类型**：[`CurrentScreen`](../../types.md#api-398c64a50413dff71644)

### 示例：屏幕活跃时定期运行任务

```el
import { screen } from "el:devices/screen.el"
import { every } from "el:concurrency/"
screen.whileActive(every(30s, () => console.stdout.writeLine("Screen is active")))
```
