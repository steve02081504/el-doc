# graphics/color-representation-plan.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/graphics.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 颜色目标驱动表示规划 {#api-65ea4b0d8d0cdaa06204}

源码：`src/stdlib/graphics/color-representation-plan.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/graphics/color-representation-plan.el#L1)

实现 `Color` 的目标驱动 `@representationPlan` 规划器（`planColor`）、显示目标契约（`DisplayColorTarget`）
以及进制原生的通用显示载体工厂（`DitColor`），由目标显示后端而非语言核心决定具体降低后的颜色载体。

## DisplayColorTarget {#api-a158c479f581642fde2e}

源码：`src/stdlib/graphics/color-representation-plan.el:44` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/graphics/color-representation-plan.el#L44)

描述显示后端偏好的颜色载体与色域/量化容差契约；具体载体类型由显示平台提供。

```el-signature
@assign(mode: "copy")
export class DisplayColorTarget
```

### 示例：描述四通道显示目标

```el
import { DisplayColorTarget, DitColor } from "el:graphics/color-representation-plan.el"
let target = DisplayColorTarget("preview", DitColor(5, 4))
```

## DitColor {#api-d8282b7002523bbfd138}

源码：`src/stdlib/graphics/color-representation-plan.el:80` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/graphics/color-representation-plan.el#L80)

构造进制原生的通用显示颜色载体类型（派生自 `Color`），按目标基数 `dit_radix()`（或显式基数）
与每通道数位宽 `channel_dits` 打包三通道或四通道颜色，不假设二进制位宽。

```el-signature
export fn DitColor(channel_dits: Number, channels: Number = 3, radix: Number | nil_t = nil): type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

### 示例：选择带透明度的四通道载体

```el
import { DitColor } from "el:graphics/color-representation-plan.el"
let PreviewPixel = DitColor(channel_dits: 5, channels: 4)
```

## planColor {#api-20922192fef19ee36a3f}

源码：`src/stdlib/graphics/color-representation-plan.el:172` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/graphics/color-representation-plan.el#L172)

`Color` 的目标驱动库级表示规划器：仅在纯显示用途、不逃逸至归档/作用域且通道色域满足目标约束时，
降低到 `display_target.carrier_type`；否则返回 `nil` 以保持完整 `Number` 精度。

```el-signature
@representationPlan(for: Color)
export fn planColor(
	facts: FactQuery,
	usage: UsageContext,
	display_target: DisplayColorTarget | nil_t = nil,
	value_symbol: Text = "color"
): RepresentationPlan | nil_t
```

**返回类型**：[`RepresentationPlan`](../language/representation-plan.md#api-fa6457ad3cb2a816995f) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

### 示例：为仅供显示的颜色请求规划

```el
// @external colorFacts: FactQuery
import { FactQuery, UsageContext } from "el:language/representation-plan.el"
import { DisplayColorTarget, DitColor, planColor } from "el:graphics/color-representation-plan.el"
let usage = UsageContext(for_display_only: t)
let target = DisplayColorTarget("preview", DitColor(5, 4))
let plan = planColor(colorFacts, usage, target)
```
