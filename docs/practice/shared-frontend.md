# 用 EL GUI 做联动控制台

> 同一块计数器出现在两个窗口里。点“控制窗口”加一，两边的数字一起变；但“展示窗口”的加一按钮从打开起就是灰的。同一份界面，为什么能有两种行为？

!!! abstract "🎯 做完这个项目，你能"
    - 用同一份定义呈现两个原生窗口，并让共享信号驱动主题切换
    - 共享业务数据，同时让一个视图拥有自己的交互状态
    - 说出将这个界面搬到浏览器还需要哪些宿主能力

    <span class="el-chip">⏱ 约 15 分钟</span> <span class="el-chip">前置：[图形程序](gui-app.md)</span>

## 目标与边界

做一个联动控制台：计数和主题放在共享定义上，两个窗口看到同一份数据；按钮可用性走各自的呈现句柄，窗口尺寸由各自的 `showWindow` 参数决定。浏览器版本只给验收条件，不在本页实现，需要另行核对[浏览器目标的运行时限制](../stdlib/gui.md#browser-target)。

做完的判断标准：

- `el run shared-counter.el` 打开两个窗口，计数都从 `脉冲 · 0` 开始
- 点“控制窗口”的“加一”，两个窗口的数字同时加一，奇偶切换配色
- “展示窗口”的“加一”始终是灰的，点不动
- 关掉两个窗口后，程序正常结束，`finally` 负责收尾

!!! note "实现状态"
    代码依据 EL 仓库的 `examples/gui/shared-views/index.el`，尚未运行。浏览器版本未验收。

## 第一步：跑起来，点一下按钮

把程序存为 `shared-counter.el`，它就是完整程序；运行 `el run shared-counter.el`。两个窗口的计数都从 0 开始。点击“控制窗口”的按钮后，两边都显示 1。

```el
import { element, appendChild, on, GuiEvent } from "el:user-interface/model.el"
import { showWindow, runWindows } from "el:user-interface/window.el"
import { Theme } from "el:user-interface/theme/"

let root = element(.Column)
root.style.padding = 20
root.style.gap = 12
let display = element(.Label, "脉冲 · 0", "count")
let meter = element(.Label, "等待输入", "meter")
let increment = element(.Button, "加一", "increment")
appendChild(root, "count", display)
appendChild(root, "meter", meter)
appendChild(root, "increment", increment)
let warm = Theme(@{primary: 0xF59E0B})
let cool = Theme(@{primary: 0x60A5FA})
root.theme = cool

let count: Number = 0
on(increment, "click", (event: GuiEvent) => {
	count++
	display.setText("脉冲 · " + Text(count))
	meter.setText(if (count % 2 == 0) "冷色信号" else "暖色信号")
	root.theme = if (count % 2 == 0) cool else warm
})

let readOnly = showWindow(root, "展示窗口", 360, 210)
try {
	let controls = showWindow(root, "控制窗口", 460, 280)
	try {
		readOnly.getById("increment").enabled = f
		runWindows(@[readOnly, controls])
	} finally {
		controls.close()
	}
} finally {
	readOnly.close()
}
```

运行后两个窗口都应显示 `脉冲 · 0` 和 `等待输入`。

两个窗口各自有一份布局、焦点和滚动位置；共享的是同一棵定义树。标题不同、尺寸不同，正好说明呈现是分开的。

!!! success "检查点"
    - [ ] 两个窗口都出现，标题分别是 `展示窗口` 和 `控制窗口`
    - [ ] 点“控制窗口”的“加一”一次，两边都显示 `脉冲 · 1`，信号变成 `暖色信号`
    - [ ] 拉宽“展示窗口”，控制窗口的尺寸和计数都不受影响

## 第二步：分清共享字段和单窗口覆盖

`display.setText(...)` 改的是共享定义，两个窗口都会重绘；`readOnly.getById("increment").enabled` 拿到的是这个窗口的呈现句柄，只改一边。这条分工想清楚，后面的浏览器版本就不用复制业务逻辑。

??? question "先猜：禁用一边的按钮，两边会一起灰掉吗？"
    不会。这里只通过 `readOnly.getById` 改一个窗口的呈现句柄。计数更新则写到共享定义 `display`，所以两边都能看到。

==计数写在共享定义上，按钮可用性走句柄。==两条通道别混用，混用时会得到“两边一起灰”或者“数字只变一边”。

!!! example "动手 30 秒"
    把“展示窗口”拉宽，再点两下“控制窗口”的按钮。检查两边是否都显示 2，且仍各自使用自己的窗口尺寸。

| 你改的位置 | 另一个窗口会变吗 | 例子 |
| --- | --- | --- |
| 共享定义的字段／文案 | 会 | `display.setText("脉冲 · 2")` |
| 某个窗口的句柄 | 不会 | `readOnly.getById("increment").enabled = f` |
| `showWindow` 的尺寸参数 | 不会 | 展示窗口 360 × 210，控制窗口 460 × 280 |

??? question "合上程序，先别翻：要让两个窗口的数字一起变，`display` 该放在哪里？提示：它不能是某个窗口的句柄。"
    放在共享定义树上，作为 `root` 的子节点。`display.setText(...)` 更新的是共享定义，两个窗口下一帧都会重绘；写成 `readOnly.getById("count").setText(...)` 就只改一个窗口。

## 从原生窗口走到网页

把同一份界面定义接到两个呈现宿主，做一个可点击的控制台和一个可投屏的只读展示台。修改共享数据时两处一起更新，各视图的焦点、窗口尺寸和按钮可用性分别变化；无需为第二个视图复制业务逻辑。

浏览器宿主需要把 EL 绘制输出接到 Canvas，同时为每处呈现同步语义 DOM 的角色、名称、焦点和动作。窗口尺寸变化、缩放、触屏和键盘输入也应通过对应事件适配。先用同一个网页里的两处呈现验收，再测跨标签页同步；跨标签页需要额外的消息与权限设计。

| 验收动作 | 应看到的结果 |
| --- | --- |
| 点控制台三次 | 两处都显示 3 和暖色信号 |
| 只改变展示台尺寸 | 展示台重新排版，控制台的焦点与计数保持 |
| 用 Tab 和读屏打开浏览器版 | 可操作按钮有名称和焦点，禁用状态能读出 |
| 断开一个呈现再重连 | 重新显示当前计数；旧的事件监听器已释放 |

## 改成你自己的

三个由易到难的改造任务，只给方向和验收标准。

1. **三种信号。** 把奇偶两种信号改成 `count % 3` 对应的三种主题色，`meter` 也显示对应文本。验收：连点三次一轮回，两个窗口的颜色和文字始终一致。
2. **加一个“减一”按钮。** 用 `appendChild` 把它挂到共享的 `root` 上，再在 `readOnly` 里用 `getById` 单独禁用；减一时两边同步。验收：展示窗口两个按钮都灰，控制窗口两个都能点，数字同步变化。
3. **第三个窗口。** 再 `showWindow` 一份同一个 `root`，只禁用其中一个按钮，并把它加进 `runWindows` 的数组。验收：三处计数同步，禁用组合互不影响，关掉全部窗口后程序正常退出。

## 卡住了？

- **现象：两个窗口的数字不同步。** 改的是某个窗口的句柄而不是共享定义。检查：调用的是 `display.setText(...)`，还是 `readOnly.getById(...).setText(...)`。
- **现象：禁用“展示窗口”的按钮，控制窗口的按钮也灰了。** 设置的是共享定义节点 `increment.enabled`，两个窗口都看得到。检查：禁用动作是否经过 `getById`。
- **现象：窗口关闭后再操作句柄报 `gui: element is no longer mounted`。** 句柄只在这个窗口的呈现存活期间有效。检查：把句柄的使用限制在 `runWindows` 返回之前。

## 带走这三样

- 同一份定义可以交给多个窗口；共享字段两处一起变，布局、焦点、尺寸各自独立。
- `getById` 返回的是单窗口句柄，适合放禁用、滚动这类只属于一个呈现的差异。
- `runWindows` 同时跑多个消息循环；收尾放进 `finally`，窗口关掉后句柄立即失效。

## 下一站：[弹球游戏](paddle-game.md)

> 计数只在你点击时变。如果位置每一帧都要自己走，谁来决定下一帧？

- 主推进：[弹球游戏](paddle-game.md)：用定时器、网格和键盘输入做出第一面球拍。
