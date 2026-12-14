# 从一行像素读取进度条

用游戏血条练习颜色识别。先在测试图上分清填充、空白和异常颜色，再判断读数是否低于 30%。程序默认只打印读数。

截图示例面向 Windows 和 Linux X11，需要宿主允许区域捕获。涉及按键时先读[前台窗口检查](desktop-macros.md)。EL 示例尚未运行。

## 校准扫描线

把下面的完整程序保存为 `bar.el`。填入血条扫描线的桌面坐标、宽度和目标窗口标题。示例把偏红像素计作填充、近黑像素计作空白。==先只输出判断，再启用按键。==

```el
import { sleep } from "el:concurrency/"
import { DesktopPoint, DesktopInput, WindowSelector, WindowTextMatch, captureScreen, imagePixel, findActiveDesktopWindow } from "el:desktop-automation/"

let width = 100
let origin = DesktopPoint(120, 80)
let target = WindowSelector(title: WindowTextMatch("换成练习窗口的完整标题"))
let dryRun = t

fn healthPercent(): Number | nil_t {
	let frame = captureScreen(origin, width, 1)
	try {
		let filled = 0
		for let x in ..width {
			let pixel = imagePixel(frame.image, x, 0)
			if (pixel.red > 150 & pixel.green < 100 & pixel.blue < 100) filled++
			else if (pixel.red > 30 | pixel.green > 30 | pixel.blue > 30) return nil
		}
		return 100 * filled / width
	} finally {
		frame.close()
	}
}

sleep(3s)
let input = if (dryRun) nil else DesktopInput()
try {
	for ..20 {
		if (findActiveDesktopWindow(target) is nil_t) break
		let percent = healthPercent()
		if (percent is nil_t) {
			console.stdout.writeLine("血条颜色不匹配，停止")
			break
		}
		console.stdout.writeLine("血量：", percent, "%")
		if (percent < 30) {
			console.stdout.writeLine("低于补药阈值")
			if (input isnot nil_t & findActiveDesktopWindow(target) isnot nil_t) input.sendKeys("Q")
			sleep(2s)
		} else sleep(250ms)
	}
} finally {
	if (input isnot nil_t) input.close()
}
```

```sh
el run bar.el
```

把扫描线放在一条前 25 像素纯红、后 75 像素黑色的测试图条上，预期输出 `血量：25%` 和 `低于补药阈值`。满血、刚好 30%、低血各测一次，只有低血触发。黑色也可能来自尚未绘制的画面，接入真实界面时，额外采样一个只会出现在血条边框上的定位像素，确认坐标和缩放对应当前界面。校准后把 `dryRun` 改为 `f`，把 `Q` 换成练习应用的药水键；每次触发后有两秒冷却，20 次采样后退出。

下面的行为假设 `dryRun` 已改为 `f`；保持 `t` 时只打印判断，不发送按键。

| 扫描线上看到 | `healthPercent()` 返回 | 程序会做什么 |
| --- | --- | --- |
| 前 25 像素红、后 75 像素黑 | `25` | 输出 `血量：25%` 和 `低于补药阈值`，并按一次 `Q` |
| 100 像素全红 | `100` | 只输出血量 |
| 混入白色边框 | `nil` | 输出 `血条颜色不匹配，停止` |

??? question "回想：为什么扫描线扫到白色边框时，程序选择停下，而不是把它算成满血？"
    答案：白色既不是“空”，也不是“填充”，而是“这条扫描线校准错了”的信号。提示：先看 `else if` 那一行，只要有一个通道超过 30、又不满足偏红条件，就返回 `nil`。宁可停下，也不要拿错误的百分比去按键。
