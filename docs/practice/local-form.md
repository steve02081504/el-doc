# 填写本机练习表单

只用本机页面上的公开练习值。先看一次成功提交，再故意填错一个字段，对比页面反馈。准备好 Python、桌面浏览器和允许模拟输入的 EL 宿主，先确认你能[识别前台窗口](desktop-macros.md)。EL 示例尚未运行。

## 启动练习页

将[登录练习页](fixtures/login-demo.html)保存到一个空目录，以 `login-demo.html` 命名。在该目录运行下面的命令，把练习页提供给本机浏览器。

```sh
python -m http.server 8766 --bind 127.0.0.1
```

保存下面的完整程序为 `login.el`，在另一扇终端运行 `el run login.el`。页面打开后应自动聚焦空账号框。如果浏览器弹出密码管理器或恢复了旧输入，先关闭弹窗并清空输入框。

```el
import { sleep } from "el:concurrency/"
import { DesktopInput, WindowSelector, WindowTextMatch, WindowTextMode, findActiveDesktopWindow, openDesktopUri } from "el:automation/desktop/"

let target = WindowSelector(title: WindowTextMatch("EL 本机登录练习 271", WindowTextMode.Contains))
fn requirePracticeWindow() {
	if (findActiveDesktopWindow(target) is nil_t) throw "练习页不在前台"
}

openDesktopUri("http://127.0.0.1:8766/login-demo.html")
for ..50 {
	if (findActiveDesktopWindow(target) isnot nil_t) break
	sleep(100ms)
}
requirePracticeWindow()
let input = DesktopInput()
try {
	requirePracticeWindow()
	input.sendText("demo")
	requirePracticeWindow()
	input.sendKeys("Tab")
	requirePracticeWindow()
	input.sendText("practice-only")
	requirePracticeWindow()
	input.sendKeys("Enter")
} finally {
	input.close()
}
```

预期页面显示“练习登录成功”。故意把教学密码改错一次，页面应改为“账号或密码不匹配”。练习页在浏览器内核对固定示例值，表单无网络提交。窗口标题和键盘焦点会受浏览器设置影响，这个例子只使用页面上公开的测试值。需要真实凭据时，应使用拥有明确站点匹配的浏览器密码管理器或以可信浏览器接口定位来源和表单的自动化，提交后核对网站返回的登录状态。

!!! success "检查点"
    - [ ] 地址是 `http://127.0.0.1:8766/login-demo.html`，标签标题含 `EL 本机登录练习 271`
    - [ ] 账号框出现 `demo`，密码框显示为圆点
    - [ ] 提交后页面显示 `练习登录成功`；把教学密码改错一次，显示 `账号或密码不匹配`
