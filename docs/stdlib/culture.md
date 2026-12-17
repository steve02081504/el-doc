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
import { contentGuidanceFor } from "el:projects/content-guidance.el"

let release = contentGuidanceFor("CN")
if (release is nil_t) {
	console.stdout.writeLine("未配置发行方案")
} else if (release.RealWorldMaps) {
	console.stdout.writeLine("显示现实地图")
} else {
	console.stdout.writeLine("隐藏现实地图")
}
```

在文件所在目录执行 `el run release.el`，预期输出如下。

```text
隐藏现实地图
```

`contentGuidanceFor` 可能返回一份 `ContentGuidance`，也可能返回 `nil`。先判断是否有预设，再读取开关。这样就能把“还没配置”和“明确关闭”分开处理。

??? question "把 CN 换成 TW，地图会显示吗？"
    当前 `TW` 没有预设，程序会输出“未配置发行方案”。换成 `KR` 可以试到“显示现实地图”分支。只有查到了方案，才有字段值可读。

!!! warning "发行入口接收两字母地区代码"
    写 `CN` 或 `TW`。直接传入语言标签 `zh-CN` 会抛出 `RangeError`。语言标签要先提取地区。

## 本机预览可以从主机读取地区

把下面的完整程序另存为 `preview.el`，执行 `el run preview.el`。locale 是系统或进程配置的语言偏好。标签 `zh-Hant-TW` 中的 `TW` 明示地区，`zh-Hant` 只说明语言和书写系统。

```el
import { currentLocaleRegion, localeRegion } from "el:culture/"

console.stdout.writeLine(localeRegion("zh-Hant-TW") ? "未指定地区")
console.stdout.writeLine(localeRegion("zh-Hant") ? "未指定地区")
console.stdout.writeLine(currentLocaleRegion() ? "未指定地区")
```

前两行预期分别是 `tw` 和“未指定地区”。最后一行取决于本机配置。拿到两字母代码后可以传给 `contentGuidanceFor` 预览。地区缺失时让预览者选择，正式发行仍使用明确的目标地区。

## 用地区设置和用户同意控制可选遥测

可选遥测包括玩法统计和可选诊断上报。`requiresTelemetryConsent` 查询产品预设，用户的选择由程序另行保存。下面的完整程序只打印判断结果，不发送数据。

```el
import { requiresTelemetryConsent } from "el:projects/telemetry.el"

fn reportChoice(consent: Bool | nil_t) {
	if (consent is nil_t) {
		if (requiresTelemetryConsent("DE")) console.stdout.writeLine("等待同意")
		else console.stdout.writeLine("尚未选择")
	} else if (consent) {
		console.stdout.writeLine("已同意")
	} else {
		console.stdout.writeLine("保持关闭")
	}
}

reportChoice(nil)
reportChoice(t)
reportChoice(f)
```

把代码保存为 `consent.el`，执行 `el run consent.el`，预期输出如下。

```text
等待同意
已同意
保持关闭
```

`nil` 表示还没有做出选择，`f` 表示拒绝或撤回。把 `DE` 改成 `CN`，第一行会变成“尚未选择”，最后一行仍是“保持关闭”。

!!! example "换一个发行版本"
    把第一个例子的目标地区改成 `KR`，把地图开关换成 `SexualActivity`，并把两条输出改成场景提示。预期进入关闭场景的分支。

!!! success "检查点"
    - [ ] 同一段地图代码能用 `CN` 和 `TW` 得到不同结果
    - [ ] 能说出本机预览和指定发行地区分别用哪个函数
    - [ ] 德国方案下，模拟未同意时可选遥测保持关闭

## 带走这三样

发行内容先查预设，再读开关。本机预览只取标签中明示的地区。遥测预设和用户选择要分别判断。

## 下一站

查阅[地区代码与语言标签](api/modules/culture/index.md)、[发行内容预设](api/modules/projects/content-guidance.md)和[可选遥测预设](api/modules/projects/telemetry.md)。
