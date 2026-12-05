# 按发行地区控制内容与遥测

> 同一个游戏可以在一个发行版本里显示现实地图，在另一个版本里隐藏它。两边可以共用同一段代码。

!!! abstract "🎯 读完这页，你能"
    - 用发行地区代码查询地图和其他内容开关
    - 在本机预览时读取主机地区配置
    - 把地区设置和用户同意一起用于控制可选遥测

    <span class="el-chip">⏱ 约 8 分钟</span> <span class="el-chip">前置：[第一个程序](../getting-started.md)</span>

## 先用目标地区决定是否显示地图

把下面的完整程序保存为 `release.el`。`CN` 是中国大陆的地区代码，`RealWorldMaps` 是现实地图的开关。

```el
import { contentGuidanceFor } from "el:culture/"

let release = contentGuidanceFor("CN")
if (release.RealWorldMaps) {
	console.stdout.writeLine("显示现实地图")
} else {
	console.stdout.writeLine("隐藏现实地图")
}
```

在文件所在目录执行 `el run release.el`，预期输出如下。

```text
隐藏现实地图
```

`release` 是一份 `ContentGuidance`，每个字段各管一项内容或行为。字段为 `t` 时进入 `if` 的分支，为 `f` 时进入 `else` 的分支。放进游戏时，把输出语句换成对应的界面操作。

??? question "先猜：把 CN 换成 TW，地图会显示吗？"
    会。当前 `TW` 没有预设，地图开关保持默认值 `t`。把 `CN` 改成 `TW` 后再次执行，预期输出是「显示现实地图」。

!!! warning "发行入口接收两字母地区代码"
    写 `CN` 或 `TW`。带语言的 `zh-CN` 和 `zh-TW` 是 locale 标签，传给 `contentGuidanceFor` 会抛出 `RangeError`。

## 本机预览可以从主机读取地区

把下面的完整程序另存为 `preview.el`，执行 `el run preview.el`。locale 是系统或进程记录的语言与地区偏好，例如 `zh-TW` 中的语言是中文，地区是 `TW`。

```el
import { currentContentGuidance } from "el:culture/"

if (currentContentGuidance().RealWorldMaps) {
	console.stdout.writeLine("显示现实地图")
} else {
	console.stdout.writeLine("隐藏现实地图")
}
```

预期输出取决于进程的 locale。`zh-CN` 对应「隐藏现实地图」，`zh-TW` 和 `zh-Hant-TW` 对应「显示现实地图」。带有效地区的标签优先使用该地区。标签缺少有效地区时，才检查语言前缀。

## 用地区设置和用户同意控制可选遥测

可选遥测包括玩法统计和可选诊断上报。德国的地区方案把 `OptionalTelemetryWithoutConsent` 设为 `f`。下面的完整程序用 `t` 和 `f` 模拟两种用户选择，程序只输出判断结果。

```el
import { contentGuidanceFor } from "el:culture/"

let release = contentGuidanceFor("DE")

fn printTelemetryDecision(withoutConsent: Bool, consentGiven: Bool) {
	if (withoutConsent | consentGiven) {
		console.stdout.writeLine("启用可选遥测")
	} else {
		console.stdout.writeLine("保持可选遥测关闭")
	}
}

printTelemetryDecision(release.OptionalTelemetryWithoutConsent, f)
printTelemetryDecision(release.OptionalTelemetryWithoutConsent, t)
```

保存为 `telemetry.el`，执行 `el run telemetry.el`，预期输出如下。

```text
保持可选遥测关闭
启用可选遥测
```

在应用里，把第二个参数换成用户对该用途的当前选择，并在用户撤回后重新应用开关。地区方案提供保守默认。判断具体采集用途时，还要核对适用的隐私要求。

!!! example "换一个发行版本"
    把第一个例子的目标地区改成 `KR`，把地图开关换成 `SexualActivity`，并把两条输出改成场景提示。预期进入关闭场景的分支。

!!! success "检查点"
    - [ ] 同一段地图代码能用 `CN` 和 `TW` 得到不同结果
    - [ ] 能说出本机预览和指定发行地区分别用哪个函数
    - [ ] 德国方案下，模拟未同意时可选遥测保持关闭

## 带走这三样

发行版本查询目标地区，本机预览读取 locale。开关直接用于 `if`。需要同意的可选遥测还要读取用户当前的选择。

## 下一站

需要查其他字段或地区参数的异常时，打开 [文化库 API](api/modules/culture/index.md)。
