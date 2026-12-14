# 给乒乓球加计分、菜单和商店

> 同一个“重开”按钮，在比赛里按下去会先问一次确认，在菜单里按下去却什么都不做。按钮没变，变的是 `phase`。

!!! abstract "🎯 做完这页，你能"
    - 在人机与同机双人之间选择，并暂停、继续或确认重开
    - 检查比赛结算、金币和换肤各自何时发生
    - 为游戏接入存档、手柄和新宿主安排独立的验收步骤

    <span class="el-chip">⏱ 约 45 分钟</span> <span class="el-chip">前置：[第一个球场](paddle-game.md)</span>

## 目标与边界

做一个能打完一局的乒乓球：两边各有一个球拍，先到 5 分结算并加 10 金币；菜单里能选人机和同机双人，暂停、重开确认和商店始终可用。存档写在运行目录的 `profile.csv`，重启后恢复余额与皮肤。

做完的判断标准：

- 选人机，球从中间发球；把球打回右侧后，右球拍朝球移动
- 同机双人时，上、下键控制左拍，左、右键控制右拍
- 任一边到 5 分时进入结算，金币加 10，再开一局比分归零
- 买下炫彩后切回经典，余额只扣一次；重开程序后余额和皮肤还在

不做的事：不做在线对战、跨平台手柄接线和浏览器宿主；这三条在最后一节只列验收条件，不在这里实现。

!!! note "实现状态"
    下方原生 GUI 例子尚未编译或运行。跨平台手柄接线、浏览器宿主和在线多人需要单独实现与验证。

## 第一步：先做能打完一局的版本

这一步做出什么：一个能从菜单打到结算的单机球场，比分、金币和商店都走同一条状态链。

新建一个练习目录，把下面这份完整程序保存为 `match.el`，运行 `el run match.el`。档案 `profile.csv` 写入当前目录，同一份档案一次只开一个游戏实例。上、下键控制左球拍。选同机双人时，第二位玩家按左、右键让右球拍上移、下移。两个球拍共用同一条移动规则。

```el
import { Grid } from "el:collections/grids.el"
import { showWindow, runWindow, element, appendChild, dataView, on, GuiEvent } from "el:user-interface/"
import { Theme } from "el:theme/"
import { publishFileAs, readOptionalFileAs } from "el:filesystem/"
import { formats } from "el:formats/"
import { FileSize } from "el:quantities/file-size.el"
import { parse_integer } from "el:number/"

let board = Grid<element: any>(16, 10, @{color: "black"})
let root = element("column")
let menu = element("row")
let status = element("label")
appendChild(root, "menu", menu)
appendChild(root, "status", status)
appendChild(root, "board", dataView(board))

let phase = "menu"
let beforeConfirm = "menu"
let mode = "cpu"
let left = 3
let right = 3
let ballX = 8
let ballY = 4
let dx = -1
let dy = 1
let leftScore = 0
let rightScore = 0
let coins = 0
let rainbowOwned = f
let rainbow = f

fn applyTheme() {
	root.theme = if (rainbow) Theme(@{primary: 0x80A7F0}) else nil
}

fn saveProfile(nextCoins: Number, owned: Bool, selected: Bool) {
	let rows = @[@["1", Text(nextCoins), if (owned) "yes" else "no", if (selected) "yes" else "no"]]
	discard(publishFileAs(formats.CSV, "profile.csv", rows))
	coins = nextCoins
	rainbowOwned = owned
	rainbow = selected
	applyTheme()
}

let rows = readOptionalFileAs(formats.CSV, "profile.csv", maximumSize: FileSize.fromAddressUnits(1024))
if (rows isnot nil_t) {
	if (rows.count != 1) throw "存档应只有一行"
	let fields = rows[0]
	if (fields.count != 4) throw "存档应有四列"
	if (fields[0] != "1") throw "未知存档版本"
	let savedCoins = Number(parse_integer(fields[1]))
	if (savedCoins < 0) throw "存档余额不能为负"
	if ((fields[2] != "yes" & fields[2] != "no") | (fields[3] != "yes" & fields[3] != "no")) throw "存档皮肤值不合法"
	if (fields[2] == "no" & fields[3] == "yes") throw "不能使用未解锁皮肤"
	coins = savedCoins
	rainbowOwned = fields[2] == "yes"
	rainbow = fields[3] == "yes"
	applyTheme()
}

fn phaseLabel(): Text {
	switch (phase) {
		case "menu" => return "主菜单：请选择比赛模式"
		case "paused" => return "暂停菜单：继续或重开"
		case "confirm" => return "重开菜单：确认或取消"
		case "finished" => return "结算"
		default => return "比赛中"
	}
}

fn paint() {
	status.text = phaseLabel() + " · " + Text(leftScore) + ":" + Text(rightScore) + " · 金币 " + Text(coins)
	for let x in ..16 {
		for let y in ..10 board[x, y] = @{color: if (rainbow) "midnightblue" else "black"}
	}
	for let offset in ..3 {
		board[1, left + offset] = @{color: if (rainbow) "cyan" else "white"}
		board[14, right + offset] = @{color: if (rainbow) "magenta" else "white"}
	}
	board[ballX, ballY] = @{color: "orange"}
}

fn serve(direction: Number) {
	ballX = 8
	ballY = 4
	dx = direction
	dy = 1
}

fn start(selected: Text) {
	mode = selected
	left = 3
	right = 3
	leftScore = 0
	rightScore = 0
	serve(-1)
	phase = "playing"
	paint()
}

fn move(top: Number, change: Number): Number {
	let next = top + change
	return if (next < 0) 0 else if (next > 7) 7 else next
}

let window = showWindow(root, "乒乓球", 840, 520)

fn action(key: Text, label: Text, handler: fn(): nil_t) {
	let button = element("button", label)
	appendChild(menu, key, button)
	on(button, "click", (event: GuiEvent) => {
		handler()
		if (phase == "playing") window.input.focus = nil
	})
}

action("solo", "人机", fn() { if (phase == "menu" | phase == "finished") start("cpu") })
action("duo", "同机双人", fn() { if (phase == "menu" | phase == "finished") start("local") })
action("pause", "暂停 / 继续", fn() {
	if (phase == "playing") phase = "paused"
	else if (phase == "paused") phase = "playing"
	paint()
})
action("restart", "重开", fn() {
	if (phase == "playing" | phase == "paused" | phase == "finished") {
		beforeConfirm = phase
		phase = "confirm"
	}
	paint()
})
action("confirm", "确认重开", fn() { if (phase == "confirm") start(mode) })
action("cancel", "取消重开", fn() { if (phase == "confirm") { phase = beforeConfirm; paint() } })
action("menu", "主菜单", fn() { phase = "menu"; paint() })
action("shop", "商店 · 炫彩 10 金币", fn() {
	if (phase != "menu" & phase != "finished") return
	if (!rainbowOwned & coins < 10) return
	let price = if (rainbowOwned) 0 else 10
	saveProfile(coins - price, t, !rainbow)
	paint()
})

window.onArrow((horizontal, vertical) => {
	if (phase != "playing") return
	left = move(left, vertical)
	if (mode == "local") right = move(right, horizontal)
	paint()
})
window.every(200ms, (timer) => {
	if (phase != "playing") return
	if (mode == "cpu" & dx > 0) {
		if (right + 1 < ballY) right = move(right, 1)
		else if (right + 1 > ballY) right = move(right, -1)
	}
	let nextY = ballY + dy
	if (nextY < 0 | nextY > 9) {
		dy = -dy
		nextY = ballY + dy
	}
	let nextX = ballX + dx
	if (dx < 0 & nextX == 1 & nextY >= left & nextY < left + 3) {
		dx = 1
		nextX = ballX + dx
	}
	if (dx > 0 & nextX == 14 & nextY >= right & nextY < right + 3) {
		dx = -1
		nextX = ballX + dx
	}
	if (nextX < 0 | nextX > 15) {
		if (nextX < 0) rightScore++
		else leftScore++
		if (leftScore == 5 | rightScore == 5) {
			phase = "finished"
			saveProfile(coins + 10, rainbowOwned, rainbow)
		} else serve(if (nextX < 0) -1 else 1)
	} else {
		ballX = nextX
		ballY = nextY
	}
	paint()
})
paint()
runWindow(window)
```

保存并运行，第一眼看到状态栏 `主菜单：请选择比赛模式 · 0:0 · 金币 0`；选“人机”后变成 `比赛中 · 0:0 · 金币 0`，球从中间出发。

按钮是常驻工具栏，`phase` 决定当前哪些动作生效。把它换成每种画面专属的按钮组时，先保留同样的状态转换。

重开确认期间球不动，只有确认后比分才归零。用两个轴控制两位玩家是本练习的键位选择，方便先验收同机双人。

??? question "先猜：暂停时球不动，是因为定时器停掉了吗？"
    不是。定时器每 200 毫秒仍在触发；回调第一行 `if (phase != "playing") return` 直接返回，所以球和比分都不动。定时器只在窗口关闭时一起取消。

暂停只是让 `phase` 离开 `"playing"`，位置和计时都留在变量里；继续时从原位接着走，不需要重新发球。

!!! example "核对暂停和结算"
    选同机双人，在 1:0 时暂停，等一秒后看球和比分是否原样。继续打到任一边 5 分，金币增加 10。点商店购买炫彩，再点一次切回经典配色，余额只扣一次。

暂停、结算和商店都靠 `phase` 和档案状态串起来；任何一步顺序错了，金币或比分就会重复计算。

!!! success "检查点"
    - [ ] 选“人机”后球从中间出发；把球打回右侧后，右球拍朝球移动
    - [ ] 暂停后等一秒，球和比分都不变，继续后从原位接着走
    - [ ] 在暂停界面点“重开”再点“取消重开”，回到暂停画面
    - [ ] 任一边先到 5 分时状态栏以 `结算` 开头，金币加 10

## 第二步：自动保存和加载

这一步做出什么：一份重启后还能读回的档案；买皮肤、结算奖励和开局检查都从它来。

程序在购买、换肤、结算时自动发布玩家档案，加载时检查格式版本、余额和皮肤状态。领取一局奖励并购买后，关闭程序再开启，检查余额、皮肤和解锁状态。用一个副本把首列版本改成 2，程序应拒绝读取该档。

要恢复未完成比赛，再保存球拍位置、球的位置和方向、模式、比分、状态及局号。以暂停状态恢复，让玩家决定何时继续。

金币、已结算局号、比赛状态应在同一次档案发布中提交。先写候选档案，发布成功后更新画面上的余额。测试关闭重开、写入失败及重复打开结算页，三个路径都不能多发金币。

??? question "合上代码：一局打完，金币加 10 和档案写入是两次独立操作吗？提示：看比分到 5 的那个分支。"
    不是。比分到 5 的同一个分支里先 `phase = "finished"`，再 `saveProfile(coins + 10, ...)`；金币更新与档案发布在同一次调用里完成。之后定时器每次都因 `phase` 不是 `"playing"` 提前返回，奖励不会重复发。

## 第三步：给游戏换宿主

这一步做出什么：一张换宿主时的验收表——同一条规则在键盘、手柄、网页和联机下分别要检查什么。

| 目标 | 接线与验收 |
| --- | --- |
| Windows、Linux | 把键盘和窗口计时转成游戏动作与固定步进。在两端分别检查键位、焦点丢失和存档目录，验证真实窗口运行 |
| 手柄 | 将方向键、方向帽或摇杆映射到同一移动动作。给模拟轴设置死区，记住设备与玩家绑定；断开时清除该设备输入 |
| 网页 | 浏览器宿主提供帧回调、Canvas、键盘和手柄、可用的本地存储。输入事件只产生动作，按累计时间推进固定步数；页面隐藏再恢复时暂停，避免补跑一大段 |
| 在线多人 | 同机双人先验收。联机房间由权威端推进球与比分，按输入序号应用动作并发送快照；重连按最新快照恢复。奖励只接受完成局号一次 |

用同一份初始状态和动作记录，在各宿主回放固定的步数，比较球、比分与结算。平台发布命令要以可用的目标工具和宿主为准。

## 改成你自己的

三个由易到难的改造任务，只给方向和验收标准。

1. **加一个发球方向选择。** 每次重新发球前让玩家选左或右，`serve` 只接收方向。验收：两种发球都能打到对面，比分只按实际漏接计算。
2. **把商店从工具栏搬到独立画面。** 用 `phase = "shop"` 显示余额、解锁状态和两个按钮，返回菜单时恢复原画面。验收：比赛中打不开商店；买完返回后余额与皮肤立即生效。
3. **记录比赛历史。** 每局结束把模式、比分和金币变化追加到另一份记录；重开程序后能读回最近几局。验收：连打三局，记录条数与比分都对得上，中途退出不留半条。

## 卡住了？

- **现象：点“重开”后画面没变化。** 菜单状态下 `restart` 不做任何事；先在比赛中或暂停时再点。检查：状态栏当前显示的是哪个画面名。
- **现象：结算后金币没有增加。** 比分到 5 的分支没跑到，或者档案发布失败。检查：状态栏是否以 `结算` 开头，再看运行目录的 `profile.csv` 是否只有一行四列。
- **现象：重启后余额回到 0。** 档案写到了另一个工作目录，或者首列不是 `1` 被拒绝。检查：确认 `profile.csv` 在运行目录；被拒绝时程序会抛“未知存档版本”。
- **现象：同机双人时右球拍不动。** 没选“同机双人”，或窗口没有键盘焦点。检查：重新选一次模式，再点一下球场后按左、右键。

## 带走这三样

- 比分到 5 才结算，奖励在结算分支发一次；`phase` 决定哪些按钮和更新生效。
- 存档一次发布一行四列，加载时校验版本、余额和皮肤组合，非法档直接拒绝。
- 换宿主只换输入与帧回调；联机奖励按完成局号只发一次。

## 下一站：[射线命中与固定步长](aim-trainer.md)

> 网格里“碰到第 1 列”很容易判断；换成三维空间后，准星和目标之间隔着一段自由空间，命中还剩下什么可算？

- 主推进：[射线命中与固定步长](aim-trainer.md)：保留输入、规则和呈现三层，把网格坐标换成三维位置、方向与射线。
