# desktop-automation/input.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/desktop-automation.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [DesktopInput.clickRepeated](#api-adc489d13e8e00da0216)

## desktop-automation/input {#api-f1897f3f47023441afdd}

源码：`src/stdlib/desktop-automation/input.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/desktop-automation/input.el#L1)

打开桌面键盘与指针输入会话，提供按键、文本、移动、点击、拖动和滚动操作。
使用 `DesktopInput()` 后应调用 `close()`；析构也会关闭后端。显式按下/抬起由调用方配对管理。

## DesktopInput {#api-568554f4935ccab451b7}

源码：`src/stdlib/desktop-automation/input.el:57` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/desktop-automation/input.el#L57)

持有一个桌面输入后端会话。合成按键/点击会配对释放；`keyDown`、`keyUp`、`buttonDown` 与 `buttonUp` 则由调用方显式配对。
会话关闭后再次操作会抛出 `DesktopError(Closed)`；`close()` 可重复调用，析构时也会关闭后端。

```el-signature
export @assign(mode: "shared") class DesktopInput
```

### 示例：输入文本并关闭会话

```el
let input = DesktopInput()
try { input.sendText("hello") }
finally { input.close() }
```

## DesktopInput.clickRepeated {#api-adc489d13e8e00da0216}

源码：`src/stdlib/desktop-automation/input.el:207` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/desktop-automation/input.el#L207)

重复点击同一桌面坐标。仅在两次点击之间等待；显式 interval 覆盖策略默认间隔。

```el-signature
fn clickRepeated(point: DesktopPoint, count: Number, button: MouseButton = MouseButton.Left, interval: ClickInterval | nil_t = nil, draw: (fn(TimeDiff, TimeDiff): TimeDiff) | nil_t = nil)
```

### 示例：用不操作桌面的测试后端记录两次点击

```el
import { DesktopInput } from "el:desktop-automation/input.el"
import { DesktopPoint } from "el:desktop-automation/geometry.el"
import { InputBackend, MouseButton } from "el:desktop-automation/input-backend.el"
import { ClickInterval, pointerPolicies, withInputPolicy } from "el:desktop-automation/pointer-policy.el"

@assign(mode: "shared")
class RecordingInput extends InputBackend {
	let events: Number = 0
	constructor() { super<InputBackend>(); init this }
	override fn pointerMove(point: DesktopPoint) {}
	override fn buttonHeldForSynthesis(button: MouseButton): Bool { return f }
	override fn buttonEvent(button: MouseButton, down: Bool) { this.events++ }
}

let backend = RecordingInput()
let input = DesktopInput(backend)
try {
	withInputPolicy(pointerPolicies.immediate, () => input.clickRepeated(DesktopPoint(15, 20), 2, interval: ClickInterval(0ms)))
	console.stdout.writeLine(backend.events)
} finally { input.close() }
```
