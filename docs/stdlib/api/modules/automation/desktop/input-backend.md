# automation/desktop/input-backend.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/automation.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## desktop-automation/input-backend {#api-460d6e3b15c5bb88a785}

源码：`src/stdlib/automation/desktop/input-backend.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/automation/desktop/input-backend.el#L1)

定义桌面输入的鼠标按钮和可扩展后端接口；平台实现通过该接口提供原生输入能力。

## MouseButton {#api-522128b9b11fecf288ff}

源码：`src/stdlib/automation/desktop/input-backend.el:17` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/automation/desktop/input-backend.el#L17)

桌面鼠标的按钮种类，包括左、中、右键和前进、后退键。

```el-signature
export enum MouseButton
```

### 示例：选择鼠标左键

```el
import { MouseButton } from "el:automation/desktop/input-backend.el"
let button = MouseButton.Left
```

## InputBackend {#api-f2d065073c9dcca52cec}

源码：`src/stdlib/automation/desktop/input-backend.el:26` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/automation/desktop/input-backend.el#L26)

桌面输入的可扩展后端。缺省实现不发送事件；平台后端或测试后端可覆写所需操作。

```el-signature
export @assign(mode: "shared") class InputBackend
```

### 示例：构造并关闭不连接桌面的基础后端

```el
import { InputBackend } from "el:automation/desktop/input-backend.el"
let backend = InputBackend()
backend.close()
```
