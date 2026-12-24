# user-interface/window.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/user-interface.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 原生窗口 {#api-1c0e1a4b5f5d4b810589}

源码：`src/stdlib/user-interface/window.el:18` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/window.el#L18)

将界面定义或数据视图挂接到宿主窗口，并提供事件循环入口；具体绘制由当前平台后端完成。

## installWindowThemes {#api-9b300e6c002e44fe8077}

源码：`src/stdlib/user-interface/window.el:149` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/window.el#L149)

将主题加载与刷新生命周期绑定到窗口；窗口关闭时刷新控制器随 View 释放。

```el-signature
export fn installWindowThemes(window, root: Definition, environment = nil, loader: (fn(any): Theme) | nil_t = nil, loaderRevision: (fn(): Number) | nil_t = nil, prepare: (fn(Bool): nil_t) | nil_t = nil)
```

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

源码：`src/stdlib/user-interface/window.el:220` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/window.el#L220)

显示本地化内容、界面定义或二维数据。

```el-signature
export fn showWindow(content = nil, title: Text | LocalizedMessage | LocalizedContent | UnlocalizedTextContent = literal("EL"), width: Number = 480, height: Number = 360, motion: MotionPolicy | nil_t = nil)
```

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

源码：`src/stdlib/user-interface/window.el:267` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/window.el#L267)

打开根定义，安装主题并运行事件循环，退出时关闭窗口。

```el-signature
export fn runWindow(root, title: Text | LocalizedMessage | LocalizedContent | UnlocalizedTextContent = literal("EL"), width: Number = 480, height: Number = 360, motion: MotionPolicy | nil_t = nil)
```

### 示例：在单个窗口显示标签

```el
import { label, runWindow } from "el:user-interface/"
runWindow(label("app.welcome"), title: "app.title")
```
