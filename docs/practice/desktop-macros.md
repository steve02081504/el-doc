# 向指定窗口发送按键

> 脚本里指定了目标编辑器，字母却敲进了刚弹出的聊天窗口。桌面按键最该先回答的不是“按什么”，而是“这一下发给了谁”。

用空白编辑器练习。每次发送前都确认前台窗口的标题。检查和发送之间仍可能发生焦点切换，练习时先关掉会接收敏感输入的窗口。按键需要桌面宿主授权。EL 示例尚未运行。

## 让编辑器收到五次按键

打开一个空白编辑器，在脚本中把 `title` 换成它当前的完整窗口标题。把下面的完整程序保存为 `tap.el`。运行后有三秒切回编辑器。

```el
import { sleep } from "el:concurrency/index.el"
import { Random } from "el:random/index.el"
import { DesktopInput, WindowSelector, WindowTextMatch, findActiveDesktopWindow } from "el:desktop-automation/index.el"

let title = "把这里换成完整窗口标题"
let target = WindowSelector(title: WindowTextMatch(title))
let random = Random()
let input = DesktopInput()
try {
	sleep(3s)
	for ..5 {
		sleep(random.integer(430..|570) * 1ms)
		if (findActiveDesktopWindow(target) is nil_t) break
		input.sendKeys("A")
	}
} finally {
	input.close()
}
```

```sh
el run tap.el
```

预期在空白编辑器中看到五个 `a`，实际字符由键盘布局、修饰键和编辑器决定。把 `A` 换成应用绑定的道具键，就得到定时使用道具的基本结构。这里的等待时间每次独立抽取，单位为毫秒。

| 名字 | 负责回答的问题 | 读代码时看哪里 |
| --- | --- | --- |
| `WindowSelector` | 目标窗口长什么样 | `WindowTextMatch(title)` 默认按完整标题相等匹配 |
| `findActiveDesktopWindow` | 现在的前台是不是它 | 每次按键前都重新问一次 |
| `DesktopInput` | 把键真正送出去 | 结束前必须调用 `close()` |

??? question "先猜：第三次按键之后切走，会发生什么？"
    循环会结束。脚本在发送下一键之前重新查前台窗口，查不到匹配就退出。查询和发送之间仍可能切换焦点，所以先用空白编辑器练习。

练习的重点不是数清收到几个 `a`，而是看“前台匹配”这条判断什么时候生效。

!!! example "动手 30 秒"
    把循环次数改成 3，保留编辑器前台，检查是否收到三次键。再跑一次，中途切走，检查脚本是否结束。

## 继续练习

- 想让脚本根据画面做判断，可以[校准屏幕读数](screen-reading.md)，先观察输出。
- 想按顺序填写多个字段，可以[填写本机练习表单](local-form.md)，对照成功和失败两种反馈。
