# projects/content-guidance.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/projects.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [ContentGuidance.ChildCharacters](#api-7e00f1ee72093fdc5a0f)
- [ContentGuidance.AttractiveWomen](#api-1916a31580e356808aa2)
- [ContentGuidance.PoliticalContent](#api-e75856bb6d71bf4d6274)
- [ContentGuidance.RealWorldMaps](#api-2e5c2a4345efa3f73445)
- [ContentGuidance.FictionalMaps](#api-7d3d5f985860e6ee9972)
- [ContentGuidance.Pornography](#api-70e52653e60bcec44641)
- [ContentGuidance.SexualInnuendo](#api-903c8bb28fc7757f4bdc)
- [ContentGuidance.SexualActivity](#api-196bf7d082261f51de76)

## 发行内容预设 {#api-6a4a48345191e92de0b0}

源码：`src/stdlib/projects/content-guidance.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L1)



## ContentGuidance {#api-c18c872e95b1b1b6bf16}

源码：`src/stdlib/projects/content-guidance.el:17` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L17)

保存地区方案的内容开关。每个字段默认为 `t`，地区方案关闭行为时将字段设为 `f`。查询返回的开关供调用方决定是否执行相应行为。

```el-signature
export @assign(mode: "copy") class ContentGuidance
```

### 示例：读取中国大陆方案的现实地图开关

```el
import { contentGuidanceFor } from "el:projects/content-guidance.el"

let release = contentGuidanceFor("CN") ? throw RangeError()
console.stdout.writeLine(release.RealWorldMaps)
```
```text
f
```

## ContentGuidance.ChildCharacters {#api-7e00f1ee72093fdc5a0f}

源码：`src/stdlib/projects/content-guidance.el:28` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L28)

是否启用儿童角色。

```el-signature
let ChildCharacters: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看美国方案是否启用儿童角色

```el
import { contentGuidanceFor } from "el:projects/content-guidance.el"
console.stdout.writeLine((contentGuidanceFor("US") ? throw RangeError()).ChildCharacters)
```
```text
f
```

## ContentGuidance.AttractiveWomen {#api-1916a31580e356808aa2}

源码：`src/stdlib/projects/content-guidance.el:40` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L40)

是否启用以漂亮外貌呈现的女性角色。

```el-signature
let AttractiveWomen: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看英国方案是否启用这类角色

```el
import { contentGuidanceFor } from "el:projects/content-guidance.el"
console.stdout.writeLine((contentGuidanceFor("GB") ? throw RangeError()).AttractiveWomen)
```
```text
f
```

## ContentGuidance.PoliticalContent {#api-e75856bb6d71bf4d6274}

源码：`src/stdlib/projects/content-guidance.el:52` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L52)

是否启用政治相关题材、对白和玩法。

```el-signature
let PoliticalContent: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看朝鲜方案是否启用政治题材

```el
import { contentGuidanceFor } from "el:projects/content-guidance.el"
console.stdout.writeLine((contentGuidanceFor("KP") ? throw RangeError()).PoliticalContent)
```
```text
f
```

## ContentGuidance.RealWorldMaps {#api-2e5c2a4345efa3f73445}

源码：`src/stdlib/projects/content-guidance.el:64` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L64)

是否启用描绘现实地理的地图。

```el-signature
let RealWorldMaps: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看中国大陆方案是否显示现实地图

```el
import { contentGuidanceFor } from "el:projects/content-guidance.el"
console.stdout.writeLine((contentGuidanceFor("CN") ? throw RangeError()).RealWorldMaps)
```
```text
f
```

## ContentGuidance.FictionalMaps {#api-7d3d5f985860e6ee9972}

源码：`src/stdlib/projects/content-guidance.el:76` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L76)

是否启用虚构世界的地图。

```el-signature
let FictionalMaps: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看中国大陆方案是否显示虚构地图

```el
import { contentGuidanceFor } from "el:projects/content-guidance.el"
console.stdout.writeLine((contentGuidanceFor("CN") ? throw RangeError()).FictionalMaps)
```
```text
f
```

## ContentGuidance.Pornography {#api-70e52653e60bcec44641}

源码：`src/stdlib/projects/content-guidance.el:88` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L88)

是否启用色情内容。

```el-signature
let Pornography: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看中国大陆方案是否启用色情内容

```el
import { contentGuidanceFor } from "el:projects/content-guidance.el"
console.stdout.writeLine((contentGuidanceFor("CN") ? throw RangeError()).Pornography)
```
```text
f
```

## ContentGuidance.SexualInnuendo {#api-903c8bb28fc7757f4bdc}

源码：`src/stdlib/projects/content-guidance.el:100` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L100)

是否启用带性暗示的对白、镜头、姿势或互动。

```el-signature
let SexualInnuendo: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看中国大陆方案是否启用性暗示

```el
import { contentGuidanceFor } from "el:projects/content-guidance.el"
console.stdout.writeLine((contentGuidanceFor("CN") ? throw RangeError()).SexualInnuendo)
```
```text
f
```

## ContentGuidance.SexualActivity {#api-196bf7d082261f51de76}

源码：`src/stdlib/projects/content-guidance.el:112` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L112)

是否启用性行为场景或互动。

```el-signature
let SexualActivity: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看韩国方案是否启用性行为场景

```el
import { contentGuidanceFor } from "el:projects/content-guidance.el"
console.stdout.writeLine((contentGuidanceFor("KR") ? throw RangeError()).SexualActivity)
```
```text
f
```

## contentGuidanceFor {#api-9ecaf267f6ee50d084ab}

源码：`src/stdlib/projects/content-guidance.el:123` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L123)

按两字母地区代码查询发行内容预设。有效地区没有预设时返回 `nil`，由调用方选择后备方案。无效代码抛出 `RangeError`。

```el-signature
export fn contentGuidanceFor(target: Text): ContentGuidance | nil_t
```

**返回类型**：[`ContentGuidance`](content-guidance.md#api-c18c872e95b1b1b6bf16) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

### 示例：用法

```el
import { contentGuidanceFor } from "el:projects/content-guidance.el"
let release = contentGuidanceFor("CN") ? throw RangeError()
console.stdout.writeLine(release.RealWorldMaps)
```
