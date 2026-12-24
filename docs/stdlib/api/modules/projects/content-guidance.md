# projects/content-guidance.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/projects.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [ContentGuidance.ChildCharacters](#api-7e00f1ee72093fdc5a0f)
- [ContentGuidance.ChildHarm](#api-4ba99c9d1a2ed4cb29ee)
- [ContentGuidance.AttractiveWomen](#api-1916a31580e356808aa2)
- [ContentGuidance.PoliticalContent](#api-e75856bb6d71bf4d6274)
- [ContentGuidance.RealWorldMaps](#api-2e5c2a4345efa3f73445)
- [ContentGuidance.FictionalMaps](#api-7d3d5f985860e6ee9972)
- [ContentGuidance.Pornography](#api-70e52653e60bcec44641)
- [ContentGuidance.SexualInnuendo](#api-903c8bb28fc7757f4bdc)
- [ContentGuidance.SexualActivity](#api-196bf7d082261f51de76)
- [ContentGuidance.UncensoredGenitalia](#api-458c675b33005dcb1eed)
- [ContentGuidance.SkeletonsAndUndead](#api-9a3a510419e1d996d226)
- [ContentGuidance.RedBlood](#api-97611f49e73feb9460f8)
- [ContentGuidance.GoreAndDismemberment](#api-a64b1cffe08357812367)
- [ContentGuidance.LgbtqContent](#api-a8cc2347f12f25009b96)
- [ContentGuidance.ReligiousContent](#api-303f3db8dad87878e993)
- [ContentGuidance.Gambling](#api-1e92a8295436aeb818b4)
- [ContentGuidance.DrugRewards](#api-f2e5b5b640b1cde5f03e)
- [ContentGuidance.AlcoholAndPork](#api-6192aef6528c84fa463a)
- [ContentGuidance.BeefAndCowHarm](#api-57ddac0a42dd24f30af5)
- [ContentGuidance.TabooSymbols](#api-c2768b1d735aa1bf4f0e)
- [ContentGuidance.RoyalCriticism](#api-a58b8f05287c19152200)

## 发行内容预设 {#api-6a4a48345191e92de0b0}

源码：`src/stdlib/projects/content-guidance.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L1)



## ContentGuidance {#api-c18c872e95b1b1b6bf16}

源码：`src/stdlib/projects/content-guidance.el:15` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L15)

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

源码：`src/stdlib/projects/content-guidance.el:24` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L24)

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

## ContentGuidance.ChildHarm {#api-4ba99c9d1a2ed4cb29ee}

源码：`src/stdlib/projects/content-guidance.el:34` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L34)

是否启用针对儿童角色的暴力、伤害或死亡表现。

```el-signature
let ChildHarm: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看日本方案是否启用伤害儿童表现

```el
import { contentGuidanceFor } from "el:projects/content-guidance.el"
console.stdout.writeLine((contentGuidanceFor("JP") ? throw RangeError()).ChildHarm)
```

```text
f
```

## ContentGuidance.AttractiveWomen {#api-1916a31580e356808aa2}

源码：`src/stdlib/projects/content-guidance.el:44` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L44)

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

源码：`src/stdlib/projects/content-guidance.el:54` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L54)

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

源码：`src/stdlib/projects/content-guidance.el:74` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L74)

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

源码：`src/stdlib/projects/content-guidance.el:84` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L84)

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

源码：`src/stdlib/projects/content-guidance.el:94` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L94)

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

源码：`src/stdlib/projects/content-guidance.el:104` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L104)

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

## ContentGuidance.UncensoredGenitalia {#api-458c675b33005dcb1eed}

源码：`src/stdlib/projects/content-guidance.el:114` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L114)

是否启用未遮挡的性器官表现。

```el-signature
let UncensoredGenitalia: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看日本方案是否启用未遮挡性器官

```el
import { contentGuidanceFor } from "el:projects/content-guidance.el"
console.stdout.writeLine((contentGuidanceFor("JP") ? throw RangeError()).UncensoredGenitalia)
```

```text
f
```

## ContentGuidance.SkeletonsAndUndead {#api-9a3a510419e1d996d226}

源码：`src/stdlib/projects/content-guidance.el:124` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L124)

是否启用骷髅、白骨、遗骸或亡灵形象。

```el-signature
let SkeletonsAndUndead: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看中国大陆方案是否启用骷髅和亡灵形象

```el
import { contentGuidanceFor } from "el:projects/content-guidance.el"
console.stdout.writeLine((contentGuidanceFor("CN") ? throw RangeError()).SkeletonsAndUndead)
```

```text
f
```

## ContentGuidance.RedBlood {#api-97611f49e73feb9460f8}

源码：`src/stdlib/projects/content-guidance.el:134` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L134)

是否启用红色血液表现。

```el-signature
let RedBlood: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看中国大陆方案是否启用红色血液

```el
import { contentGuidanceFor } from "el:projects/content-guidance.el"
console.stdout.writeLine((contentGuidanceFor("CN") ? throw RangeError()).RedBlood)
```

```text
f
```

## ContentGuidance.GoreAndDismemberment {#api-a64b1cffe08357812367}

源码：`src/stdlib/projects/content-guidance.el:144` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L144)

是否启用写实断肢、内脏外露、斩首或极端血腥暴力表现。

```el-signature
let GoreAndDismemberment: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看日本方案是否启用写实断肢表现

```el
import { contentGuidanceFor } from "el:projects/content-guidance.el"
console.stdout.writeLine((contentGuidanceFor("JP") ? throw RangeError()).GoreAndDismemberment)
```

```text
f
```

## ContentGuidance.LgbtqContent {#api-a8cc2347f12f25009b96}

源码：`src/stdlib/projects/content-guidance.el:154` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L154)

是否启用同性恋、跨性别等 LGBTQ+ 恋爱或身份表现。

```el-signature
let LgbtqContent: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看沙特方案是否启用 LGBTQ+ 题材

```el
import { contentGuidanceFor } from "el:projects/content-guidance.el"
console.stdout.writeLine((contentGuidanceFor("SA") ? throw RangeError()).LgbtqContent)
```

```text
f
```

## ContentGuidance.ReligiousContent {#api-303f3db8dad87878e993}

源码：`src/stdlib/projects/content-guidance.el:164` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L164)

是否启用现实宗教神祇、教义、宗教组织或亵渎相关表现。

```el-signature
let ReligiousContent: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看印度方案是否启用宗教神祇表现

```el
import { contentGuidanceFor } from "el:projects/content-guidance.el"
console.stdout.writeLine((contentGuidanceFor("IN") ? throw RangeError()).ReligiousContent)
```

```text
f
```

## ContentGuidance.Gambling {#api-1e92a8295436aeb818b4}

源码：`src/stdlib/projects/content-guidance.el:174` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L174)

是否启用现实赌博玩法或类赌博的付费随机开箱机制。

```el-signature
let Gambling: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看比利时方案是否启用赌博与付费随机开箱

```el
import { contentGuidanceFor } from "el:projects/content-guidance.el"
console.stdout.writeLine((contentGuidanceFor("BE") ? throw RangeError()).Gambling)
```

```text
f
```

## ContentGuidance.DrugRewards {#api-f2e5b5b640b1cde5f03e}

源码：`src/stdlib/projects/content-guidance.el:184` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L184)

是否启用现实毒品或违禁药物的正面呈现与增益机制。

```el-signature
let DrugRewards: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看澳大利亚方案是否启用毒品增益机制

```el
import { contentGuidanceFor } from "el:projects/content-guidance.el"
console.stdout.writeLine((contentGuidanceFor("AU") ? throw RangeError()).DrugRewards)
```

```text
f
```

## ContentGuidance.AlcoholAndPork {#api-6192aef6528c84fa463a}

源码：`src/stdlib/projects/content-guidance.el:194` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L194)

是否启用酒精或猪肉的正面呈现与消费互动。

```el-signature
let AlcoholAndPork: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看阿联酋方案是否启用酒精与猪肉表现

```el
import { contentGuidanceFor } from "el:projects/content-guidance.el"
console.stdout.writeLine((contentGuidanceFor("AE") ? throw RangeError()).AlcoholAndPork)
```

```text
f
```

## ContentGuidance.BeefAndCowHarm {#api-57ddac0a42dd24f30af5}

源码：`src/stdlib/projects/content-guidance.el:204` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L204)

是否启用牛肉消费或伤害牛类的表现。

```el-signature
let BeefAndCowHarm: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看印度方案是否启用牛肉或伤害牛类表现

```el
import { contentGuidanceFor } from "el:projects/content-guidance.el"
console.stdout.writeLine((contentGuidanceFor("IN") ? throw RangeError()).BeefAndCowHarm)
```

```text
f
```

## ContentGuidance.TabooSymbols {#api-c2768b1d735aa1bf4f0e}

源码：`src/stdlib/projects/content-guidance.el:214` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L214)

是否启用当地高敏感历史符号、禁忌手势或争议主权标识。

```el-signature
let TabooSymbols: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看德国方案是否启用敏感历史符号

```el
import { contentGuidanceFor } from "el:projects/content-guidance.el"
console.stdout.writeLine((contentGuidanceFor("DE") ? throw RangeError()).TabooSymbols)
```

```text
f
```

## ContentGuidance.RoyalCriticism {#api-a58b8f05287c19152200}

源码：`src/stdlib/projects/content-guidance.el:224` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L224)

是否启用涉及当地王室或君主的批评、调侃与敏感题材。

```el-signature
let RoyalCriticism: Bool
```

**类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：查看泰国方案是否启用涉及王室的敏感题材

```el
import { contentGuidanceFor } from "el:projects/content-guidance.el"
console.stdout.writeLine((contentGuidanceFor("TH") ? throw RangeError()).RoyalCriticism)
```

```text
f
```

## contentGuidanceFor {#api-9ecaf267f6ee50d084ab}

源码：`src/stdlib/projects/content-guidance.el:234` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/projects/content-guidance.el#L234)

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
