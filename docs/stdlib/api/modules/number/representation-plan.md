# number/representation-plan.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/number.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 数值库级表示规划 {#api-77bccef68a7e05fb1a4e}

源码：`src/stdlib/number/representation-plan.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/representation-plan.el#L1)

提供显式的数值表示规划查询与仿射整数载体（`AffineDitInt`），
严格按 `dit_radix()`、`address_unit_dits()` 与 `R^E` 指数模型选择底层数值表示。

## TargetNumericInfo {#api-f3fdb5b919ee53bf9917}

源码：`src/stdlib/number/representation-plan.el:81` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/representation-plan.el#L81)

默认取当前目标的基数、地址单元宽与最快整数宽。模拟另一目标时显式给出字宽指数 E，字宽为 R^E dit。

```el-signature
@assign(mode: "copy")
export class TargetNumericInfo
```

### 示例：读取当前目标的基数

```el
import { TargetNumericInfo } from "el:number/representation-plan.el"
let target = TargetNumericInfo()
let base = target.radix
```

## DitIntWidthSpec {#api-9685988b54e4cf00f3dc}

源码：`src/stdlib/number/representation-plan.el:127` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/representation-plan.el#L127)

`pick_dit_int_digits` 返回的进制原生整数宽度与符号选择结果。

```el-signature
@assign(mode: "copy")
export class DitIntWidthSpec
```

### 示例：按目标基数描述一个无符号数位

```el
import { TargetNumericInfo, DitIntWidthSpec } from "el:number/representation-plan.el"
let base = TargetNumericInfo().radix
let width = DitIntWidthSpec(1, f, base, t, base, 0, base - 1)
```

## pick_dit_int_digits {#api-580d22583c585ff0b977}

源码：`src/stdlib/number/representation-plan.el:176` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/representation-plan.el#L176)

为闭整数区间 `[min_val, max_val]` 在目标基数 `target.radix` 下选择最紧凑的 `DitInt<digits, signed: signed>` 宽度。
无符号域为 `[0, R^N - 1]`，有符号域为 `[-floor(R^N / 2), ceil(R^N / 2) - 1]`；支持 `digits == 0` 边界。

```el-signature
export fn pick_dit_int_digits(min_val: Number, max_val: Number, target: TargetNumericInfo): DitIntWidthSpec
```

**返回类型**：[`DitIntWidthSpec`](representation-plan.md#api-9685988b54e4cf00f3dc)

### 示例：为有符号温差选择数位宽度

```el
import { pick_dit_int_digits, TargetNumericInfo } from "el:number/representation-plan.el"
let layout = pick_dit_int_digits(-30, 45, TargetNumericInfo())
```

## AffineQuotientBounds {#api-2399f71681b8a9e78a87}

源码：`src/stdlib/number/representation-plan.el:205` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/representation-plan.el#L205)

仿射编码 `x = a * scale + bias` 在 `[min_val, max_val]` 下对应的整数商边界；负 `scale` 翻转端点。

```el-signature
@assign(mode: "copy")
export class AffineQuotientBounds
```

### 示例：记录正向映射的商范围

```el
import { AffineQuotientBounds } from "el:number/representation-plan.el"
let range = AffineQuotientBounds(0, 4, f)
```

## AffineDitInt {#api-4966060dff613be68be9}

源码：`src/stdlib/number/representation-plan.el:234` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/representation-plan.el#L234)

进制原生的仿射编码整数载体：继承自 `Number`，保存整数商 `a`，还原精确值 `x = a * scale + bias`。
校验 `scale != 0`、精确整除性 `(x - bias) % scale == 0` 及商值域边界，转发 `(epsilon, overflow)` 合同，不支持直接 `ref` 别名寻址。

```el-signature
@assign(mode: "copy")
export class AffineDitInt extends Number
```

### 示例：将商 3 解码为奇数 7

```el
import { AffineDitInt } from "el:number/representation-plan.el"
let stored = AffineDitInt(3, scale: 2, bias: 1, digits: 3)
let value = stored.decode()
```

## AffineDitIntCarrier {#api-44423906369c42c56b94}

源码：`src/stdlib/number/representation-plan.el:337` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/representation-plan.el#L337)

为固定仿射编码参数与 `(epsilon, overflow)` 生成派生自 `AffineDitInt`（进而 `Number`）的具体载体类型。

```el-signature
export fn AffineDitIntCarrier(
	scale: Number,
	bias: Number,
	digits: Number,
	signed: Bool = f,
	radix: Number = Number(dit_radix()),
	epsilon: Number | nil_t = nil,
	overflow: OverflowMode = .Undefined
): type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

### 示例：按奇数序列存储数值

```el
import { AffineDitIntCarrier } from "el:number/representation-plan.el"
let Odd = AffineDitIntCarrier(scale: 2, bias: 1, digits: 3)
let stored = Odd(7)
```

## BigInt {#api-f5dc034daf8452b731a1}

源码：`src/stdlib/number/representation-plan.el:371` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/representation-plan.el#L371)

创建派生自 `Number` 的任意精度整数载体类型，转发 `(epsilon, overflow)` 合同。

```el-signature
export fn BigInt(epsilon = nil, overflow: OverflowMode = .Undefined): type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

### 示例：将负整数存入任意精度载体

```el
import { BigInt } from "el:number/representation-plan.el"
let Whole = BigInt()
let debt = Whole(-72)
```

## ExactRational {#api-ca795d8781d6a04f515d}

源码：`src/stdlib/number/representation-plan.el:394` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/representation-plan.el#L394)

创建派生自 `Number` 的精确有理数载体类型，转发 `(epsilon, overflow)` 合同。无序值由独立的 nil 状态保留。

```el-signature
export fn ExactRational(epsilon = nil, overflow: OverflowMode = .Undefined): type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

### 示例：精确保留三分之一

```el
import { ExactRational } from "el:number/representation-plan.el"
let Ratio = ExactRational()
let third = Ratio(Number(1) / 3)
```

## pick_dit_float_layout {#api-9efd8b5fc36ffcfa502e}

源码：`src/stdlib/number/representation-plan.el:434` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/representation-plan.el#L434)

为一次已获准的最近偶数舍入计算布局。只使用给定目标的数学模型，不在宿主上创建异目标 DitFloat。
有限闭区间内的每个精确结果都须能舍入到区间内，且绝对误差不超过 epsilon。

```el-signature
export fn pick_dit_float_layout(bounds: BoundsResult, epsilon: Number, target: TargetNumericInfo): DigitFloatLayout | nil_t
```

**返回类型**：[`DigitFloatLayout`](../../types.md#api-99e0bef2eac4d138176b) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

### 示例：按单位区间和误差预算查询候选布局

```el
import { BoundsResult, BoundsStatus } from "el:language/representation-plan.el"
import { pick_dit_float_layout, TargetNumericInfo } from "el:number/representation-plan.el"
let bounds = BoundsResult(BoundsStatus.Bounded, 0, 1, t, t)
let candidate = pick_dit_float_layout(bounds, Number(1) / 1000, TargetNumericInfo())
```

## planNumber {#api-bcdab8f62724e600492a}

源码：`src/stdlib/number/representation-plan.el:659` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/representation-plan.el#L659)

仅为有整数证据的值选择可逆编码。缺少证据时保留完整 Number。
跨目标模型可查询宽度与浮点布局；本机不能实例化的目标载体保留精确表示。

```el-signature
export fn planNumber(
	value_symbol: Text,
	facts: FactQuery,
	target: TargetNumericInfo = TargetNumericInfo(),
	epsilon: Number | nil_t = nil,
	overflow: OverflowMode = .Undefined,
	usage: UsageContext | nil_t = nil
): RepresentationPlan
```

**返回类型**：[`RepresentationPlan`](../language/representation-plan.md#api-fa6457ad3cb2a816995f)

### 示例：用调用方提供的事实请求精确表示

```el
// @external sampleFacts: FactQuery
import { FactQuery } from "el:language/representation-plan.el"
import { planNumber } from "el:number/representation-plan.el"
let plan = planNumber("distance", sampleFacts, epsilon: 0)
```
