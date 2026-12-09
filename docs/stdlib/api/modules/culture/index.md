# culture/index.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/culture.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [ContentGuidance.ChildCharacters](#api-3883092a40ccb8436e2c)
- [ContentGuidance.AttractiveWomen](#api-b158b70dea9bf72acea3)
- [ContentGuidance.PoliticalContent](#api-2bc6bb92eff7c79b3932)
- [ContentGuidance.RealWorldMaps](#api-ab447fe4c323b99b2abe)
- [ContentGuidance.FictionalMaps](#api-9faabc28ba149368ad60)
- [ContentGuidance.Pornography](#api-9fa1b97b3b88e9bfba5d)
- [ContentGuidance.SexualInnuendo](#api-bfd7c3a9c8970f6d44c7)
- [ContentGuidance.SexualActivity](#api-b0ecb5d2b93dc7519462)
- [ContentGuidance.OptionalTelemetryWithoutConsent](#api-e3563af869ff9c6bb64b)

## 内容发行环境 {#api-b61b0226dcd6072bf4a4}

源码：`src/stdlib/culture/index.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/culture/index.el#L1)

为游戏和应用提供按发行地区查询的内容与隐私开关。

## ContentGuidance {#api-30020c5d63e9b7d2b7bb}

源码：`src/stdlib/culture/index.el:20` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/culture/index.el#L20)

保存地区方案的内容与隐私开关。每个字段默认为 `t`，地区方案关闭行为时将字段设为 `f`。查询返回的开关供调用方决定是否执行相应行为。

```el-signature
export @assign(mode: "copy") class ContentGuidance
```

### 示例：读取中国大陆方案中两个开关

```el
import { contentGuidanceFor } from "el:culture/"

let release = contentGuidanceFor("CN")
console.stdout.writeLine(release.RealWorldMaps, " ", release.OptionalTelemetryWithoutConsent)
```
```text
f t
```

## ContentGuidance.ChildCharacters {#api-3883092a40ccb8436e2c}

源码：`src/stdlib/culture/index.el:31` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/culture/index.el#L31)

是否启用儿童角色。

```el-signature
let ChildCharacters: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看美国方案是否启用儿童角色

```el
import { contentGuidanceFor } from "el:culture/"
console.stdout.writeLine(contentGuidanceFor("US").ChildCharacters)
```
```text
f
```

## ContentGuidance.AttractiveWomen {#api-b158b70dea9bf72acea3}

源码：`src/stdlib/culture/index.el:43` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/culture/index.el#L43)

是否启用以漂亮外貌呈现的女性角色。

```el-signature
let AttractiveWomen: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看英国方案是否启用这类角色

```el
import { contentGuidanceFor } from "el:culture/"
console.stdout.writeLine(contentGuidanceFor("GB").AttractiveWomen)
```
```text
f
```

## ContentGuidance.PoliticalContent {#api-2bc6bb92eff7c79b3932}

源码：`src/stdlib/culture/index.el:55` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/culture/index.el#L55)

是否启用政治相关题材、对白和玩法。

```el-signature
let PoliticalContent: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看朝鲜方案是否启用政治题材

```el
import { contentGuidanceFor } from "el:culture/"
console.stdout.writeLine(contentGuidanceFor("KP").PoliticalContent)
```
```text
f
```

## ContentGuidance.RealWorldMaps {#api-ab447fe4c323b99b2abe}

源码：`src/stdlib/culture/index.el:67` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/culture/index.el#L67)

是否启用描绘现实地理的地图。

```el-signature
let RealWorldMaps: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看中国大陆方案是否显示现实地图

```el
import { contentGuidanceFor } from "el:culture/"
console.stdout.writeLine(contentGuidanceFor("CN").RealWorldMaps)
```
```text
f
```

## ContentGuidance.FictionalMaps {#api-9faabc28ba149368ad60}

源码：`src/stdlib/culture/index.el:79` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/culture/index.el#L79)

是否启用虚构世界的地图。

```el-signature
let FictionalMaps: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看中国大陆方案是否显示虚构地图

```el
import { contentGuidanceFor } from "el:culture/"
console.stdout.writeLine(contentGuidanceFor("CN").FictionalMaps)
```
```text
f
```

## ContentGuidance.Pornography {#api-9fa1b97b3b88e9bfba5d}

源码：`src/stdlib/culture/index.el:91` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/culture/index.el#L91)

是否启用色情内容。

```el-signature
let Pornography: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看中国大陆方案是否启用色情内容

```el
import { contentGuidanceFor } from "el:culture/"
console.stdout.writeLine(contentGuidanceFor("CN").Pornography)
```
```text
f
```

## ContentGuidance.SexualInnuendo {#api-bfd7c3a9c8970f6d44c7}

源码：`src/stdlib/culture/index.el:103` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/culture/index.el#L103)

是否启用带性暗示的对白、镜头、姿势或互动。

```el-signature
let SexualInnuendo: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看中国大陆方案是否启用性暗示

```el
import { contentGuidanceFor } from "el:culture/"
console.stdout.writeLine(contentGuidanceFor("CN").SexualInnuendo)
```
```text
f
```

## ContentGuidance.SexualActivity {#api-b0ecb5d2b93dc7519462}

源码：`src/stdlib/culture/index.el:115` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/culture/index.el#L115)

是否启用性行为场景或互动。

```el-signature
let SexualActivity: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看韩国方案是否启用性行为场景

```el
import { contentGuidanceFor } from "el:culture/"
console.stdout.writeLine(contentGuidanceFor("KR").SexualActivity)
```
```text
f
```

## ContentGuidance.OptionalTelemetryWithoutConsent {#api-e3563af869ff9c6bb64b}

源码：`src/stdlib/culture/index.el:127` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/culture/index.el#L127)

是否允许在用户同意前启动可选遥测。欧洲经济区和英国的方案将此项设为 `f`。

```el-signature
let OptionalTelemetryWithoutConsent: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看德国方案是否允许未经同意的可选遥测

```el
import { contentGuidanceFor } from "el:culture/"
console.stdout.writeLine(contentGuidanceFor("DE").OptionalTelemetryWithoutConsent)
```
```text
f
```

## contentGuidanceFor {#api-77739587a5b94e02f8a0}

源码：`src/stdlib/culture/index.el:209` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/culture/index.el#L209)

按目标发行地区查询内容与隐私开关。

```el-signature
export fn contentGuidanceFor(regionCode: Text): ContentGuidance
```

**返回类型**：[`ContentGuidance`](index.md#api-30020c5d63e9b7d2b7bb)

**参数**：regionCode ISO 3166-1 alpha-2 两字母地区代码，大小写均可。

**返回值**：该地区的 `ContentGuidance`。合法地区暂无方案时，各字段保持默认值 `t`。

**失败与异常**：代码不属于已分配的 ISO 3166-1 alpha-2 地区代码时抛出 `RangeError`。

### 示例：对比中国大陆和台湾地区的地图开关

```el
import { contentGuidanceFor } from "el:culture/"

console.stdout.writeLine(contentGuidanceFor("CN").RealWorldMaps)
console.stdout.writeLine(contentGuidanceFor("TW").RealWorldMaps)
```
```text
f
t
```

参见：[culture/index::ContentGuidance](index.md#api-30020c5d63e9b7d2b7bb)

参见：[culture/index::currentContentGuidance](index.md#api-ca363d0876734e2aef0e)

## currentContentGuidance {#api-ca363d0876734e2aef0e}

源码：`src/stdlib/culture/index.el:231` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/culture/index.el#L231)

按主机当前配置的 locale 查询内容与隐私开关。locale 描述语言与地区偏好。

```el-signature
export fn currentContentGuidance(): ContentGuidance
```

**返回类型**：[`ContentGuidance`](index.md#api-30020c5d63e9b7d2b7bb)

**返回值**：匹配地区的 `ContentGuidance`。先使用 locale 中的有效地区，再尝试语言前缀默认值。无法匹配地区方案时，各字段保持默认值 `t`。

**注意**：依次读取 `LC_ALL`、`LC_MESSAGES`、`LANG`。Windows 在三个环境变量均未设置时读取用户首选界面语言。

### 示例：显示当前主机方案的地图开关

```el
import { currentContentGuidance } from "el:culture/"

if (currentContentGuidance().RealWorldMaps) {
	console.stdout.writeLine("显示现实地图")
} else {
	console.stdout.writeLine("隐藏现实地图")
}
```

参见：[culture/index::ContentGuidance](index.md#api-30020c5d63e9b7d2b7bb)

参见：[culture/index::contentGuidanceFor](index.md#api-77739587a5b94e02f8a0)
