# user-interface/platform/windows/window.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/user-interface.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 成员总览

- [WindowTimer.cancel](#api-8629377d5cfbe5cd888b)
- [Window.theme](#api-e300f3030755d4c6f210)
- [Window.onArrow](#api-0d5ac5569f84380b00ef)
- [Window.every](#api-397c3dde87e61de92229)
- [Window.getById](#api-10abbed4e4f712c61c10)

## Windows 窗口后端 {#api-d5cc2fc198b485a29d89}

源码：`src/stdlib/user-interface/platform/windows/window.el:30` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/platform/windows/window.el#L30)

实现 Windows 原生窗口、窗口事件循环、定时器和界面元素查找接口。

## WindowTimer {#api-9b651467460e89936d5f}

源码：`src/stdlib/user-interface/platform/windows/window.el:263` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/platform/windows/window.el#L263)

由窗口拥有的定时器句柄；取消会停止后续回调并释放回调捕获。

```el-signature
export class WindowTimer
```

### 示例：创建一个窗口定时器

```el
// @external window: Window, updateClock: fn(): nil_t
let timer = window.every(1s, tick => updateClock())
```
不再需要时调用 `timer.cancel()` 停止定时器。

## WindowTimer.cancel {#api-8629377d5cfbe5cd888b}

源码：`src/stdlib/user-interface/platform/windows/window.el:282` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/platform/windows/window.el#L282)

停止定时器并释放其回调；重复调用不会产生额外副作用。

```el-signature
fn cancel()
```

**注意**：只能从创建定时器的线程调用。

### 示例：停止定时器

```el
timer.cancel()
```

## Window {#api-9dc34e68c5ad778621d4}

源码：`src/stdlib/user-interface/platform/windows/window.el:308` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/platform/windows/window.el#L308)

表示一个原生窗口及其界面视图、输入状态、绘制主题和窗口级资源。

```el-signature
export class Window
```

### 示例：创建窗口

```el
let window = showWindow(element(.Label, "app.hello", "status"))
```
配置完成后调用 `runWindow(window)` 运行事件循环并关闭窗口。

## Window.theme {#api-e300f3030755d4c6f210}

源码：`src/stdlib/user-interface/platform/windows/window.el:377` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/platform/windows/window.el#L377)

读取或替换窗口的绘制主题；赋值后立即刷新绘制。

```el-signature
get theme(): PaintTheme
```

**返回类型**：[`PaintTheme`](../../drawing.md#api-4be1353cf98b66267dcf)

### 示例：设置深色绘制主题（需调用方提供对象或绑定）

```el
window.theme = darkPaintTheme()
```

## Window.onArrow {#api-0d5ac5569f84380b00ef}

源码：`src/stdlib/user-interface/platform/windows/window.el:1016` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/platform/windows/window.el#L1016)

设置窗口级方向键处理器；没有元素焦点时接收方向键按下事件。

```el-signature
fn onArrow(action)
```

**参数**：action 接收 dx、dy 的回调；传入 nil 移除处理器。

### 示例：注册方向键处理

```el
// @external moveSelection: fn(Number, Number): nil_t
window.onArrow((dx, dy) => moveSelection(dx, dy))
```

## Window.every {#api-397c3dde87e61de92229}

源码：`src/stdlib/user-interface/platform/windows/window.el:1033` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/platform/windows/window.el#L1033)

注册窗口级近似定时器，窗口关闭时自动取消。

```el-signature
@discardable fn every(interval: TimeDiff, action): WindowTimer
```

**返回类型**：[`WindowTimer`](window.md#api-9b651467460e89936d5f)

**参数**：interval 固定时长，范围 10ms 到 2147483647ms。Windows 定时器向上取整到整毫秒。

**参数**：action 每次触发时接收 WindowTimer 的回调。

**返回值**：可用于取消定时器的句柄。

**失败与异常**：间隔无效、窗口关闭或原生定时器创建失败时抛出错误。

### 示例：每秒更新标签（需调用方提供对象或绑定）

```el
let label = window.getById("status")
discard(window.every(1s, tick => label.setText("app.updated")))
```

## Window.getById {#api-10abbed4e4f712c61c10}

源码：`src/stdlib/user-interface/platform/windows/window.el:1112` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/platform/windows/window.el#L1112)

按精确 id 获取当前呈现中的元素句柄。

```el-signature
fn getById(id: Text): ElementHandle
```

**返回类型**：[`ElementHandle`](../../../../types.md#api-39bd689370affc26fc34)

**参数**：id 非空且在挂载视图中唯一的元素标识。

**返回值**：对应出现位置的 ElementHandle。

**失败与异常**：id 不存在或元素已卸载时抛出错误。

### 示例：更新已挂载标签

```el
let label = window.getById("status")
label.setText("app.ready")
```

## runWindow {#api-5a35178b26a593b8361d}

源码：`src/stdlib/user-interface/platform/windows/window.el:1236` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/platform/windows/window.el#L1236)

运行单个窗口的事件循环，并在退出时关闭窗口。

```el-signature
export fn runWindow(window: Window)
```

**参数**：window 要运行的窗口。

### 示例：运行窗口直到关闭

```el
// @external window: Window
runWindow(window)
```

## runWindows {#api-d58299be18ae530eb594}

源码：`src/stdlib/user-interface/platform/windows/window.el:1261` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/platform/windows/window.el#L1261)

在同一事件循环中运行多个窗口；循环退出时关闭列表中的窗口。

```el-signature
export fn runWindows(windows: Window[])
```

**参数**：windows 要运行的窗口集合。

### 示例：同时运行两个窗口

```el
// @external firstWindow: Window, secondWindow: Window
runWindows(@[firstWindow, secondWindow])
```
