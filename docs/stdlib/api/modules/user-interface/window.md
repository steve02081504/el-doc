# user-interface/window.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/user-interface.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 原生窗口 {#api-1c0e1a4b5f5d4b810589}

源码：`src/stdlib/user-interface/window.el:22` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/window.el#L22)

将界面定义或数据视图挂接到宿主窗口，并提供事件循环入口；具体绘制由当前平台后端完成。

## Window {#api-a6abd09b5cd7cd8f59b7}

源码：`src/stdlib/user-interface/window.el:213` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/window.el#L213)

当前目标平台的原生窗口句柄类型，由所选图形后端提供具体实现。

```el-signature
export let Window: type = PlatformWindow
```

**类型**：[`type`](../../../../reference/language/types.md)

### 示例：在函数签名中接收窗口列表

```el
import { Window, runWindows } from "el:user-interface/window.el"
fn runAll(windows: Window[]) {
	runWindows(windows)
}
```

## runWindows {#api-ec706e9ac015fae45fca}

源码：`src/stdlib/user-interface/window.el:257` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/window.el#L257)

运行一组原生窗口的事件循环，直到所有窗口关闭。

```el-signature
export fn runWindows(windows: Window[])
```

**参数**：windows 要同时运行的原生窗口列表。

### 示例：运行多个原生窗口

```el
import { Window, runWindows } from "el:user-interface/window.el"
fn runAll(windows: Window[]) {
	runWindows(windows)
}
```

## installWindowThemes {#api-9b300e6c002e44fe8077}

源码：`src/stdlib/user-interface/window.el:281` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/window.el#L281)

将主题加载与刷新生命周期绑定到窗口；窗口关闭时刷新控制器随 View 释放。

```el-signature
export fn installWindowThemes(window: Window, root: Definition, environment: LocalThemeEnvironment | nil_t = nil, loader: (fn(any): Theme) | nil_t = nil, loaderRevision: (fn(): Number) | nil_t = nil, prepare: (fn(Bool): nil_t) | nil_t = nil): Window
```

**返回类型**：[`Window`](window.md#api-a6abd09b5cd7cd8f59b7)

**参数**：window 已创建的原生窗口。

**参数**：root 窗口视图的根定义。

**参数**：environment 可选的主题环境。

**参数**：loader 可选的主题加载回调。

**参数**：loaderRevision 可选的加载器修订号回调，用于判断缓存是否过期。

**参数**：prepare 可选的刷新前准备回调。

**返回值**：已安装主题刷新的窗口。

### 示例：用默认主题打开定义

```el
let window = showWindow(element(.Label, "app.welcome"))
runWindow(window)
```

## showWindow {#api-3906d489e4796caf3b0c}

源码：`src/stdlib/user-interface/window.el:352` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/window.el#L352)

显示本地化内容、界面定义或二维数据。

```el-signature
export fn showWindow(content: WindowContent | nil_t = nil, title: WindowTitle = literal("EL"), width: Number = 480, height: Number = 360, motion: MotionPolicy | nil_t = nil): Window
```

**返回类型**：[`Window`](window.md#api-a6abd09b5cd7cd8f59b7)

**参数**：content 窗口内容，省略时使用空列。

**参数**：title 标题键或显式原文。

**参数**：width 初始宽度。

**参数**：height 初始高度。

**返回值**：安装默认主题的新窗口。

### 示例：显示文字

```el
let window = showWindow("app.welcome", title: "app.title")
runWindow(window)
```

### 示例：在布局中显示表格

```el
// @external rows: Tensor<element: Number>
let window = showWindow(rows)
runWindow(window)
```

<span id="api-8b501c576be5bc4c88fd"></span>

## runWindow~definition {#api-95c50f058a1ef0f4b539}

源码：`src/stdlib/user-interface/window.el:399` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/window.el#L399)

打开根定义，安装主题并运行事件循环，退出时关闭窗口。

```el-signature
export fn runWindow(root: WindowContent, title: WindowTitle = literal("EL"), width: Number = 480, height: Number = 360, motion: MotionPolicy | nil_t = nil)
```

### 示例：在单个窗口显示标签

```el
import { label, runWindow } from "el:user-interface/"
runWindow(label("app.welcome"), title: "app.title")
```
