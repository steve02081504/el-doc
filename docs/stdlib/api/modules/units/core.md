# units/core.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/units.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [Quantity.inUnit](#api-2750ca6f68ab784c1945)
- [Quantity.standardText](#api-4ac6cde63fa13cc83ff3)

## 单位与量 {#api-706adb5f0c687980abce}

源码：`src/stdlib/units/core.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/core.el#L1)

线性单位、携带单位的量及其转换。

## Unit {#api-59cfa52bcbc40973a040}

源码：`src/stdlib/units/core.el:100` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/core.el#L100)

带量纲、比例和符号的线性单位。比例必须为有限正数。

```el-signature
export @assign(mode: "copy") @readonly(fields: t) class Unit
```

### 示例：使用示例

```el
import { metre } from "el:units/"
import /^operator / from "el:units/"
let length = 2metre
```

## Quantity {#api-e3b39160772294c021c5}

源码：`src/stdlib/units/core.el:218` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/core.el#L218)

携带数值及其表示单位的量类型。同量纲单位之间可转换。

```el-signature
export fn Quantity(element: type = Number, dimension: type | Dimension = Dimension, contract: PrecisionKind | nil_t = nil): type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

### 示例：使用示例

```el
import { centimetre } from "el:units/"
import /^operator / from "el:units/"
let length = 125centimetre
```

## Quantity.inUnit {#api-2750ca6f68ab784c1945}

源码：`src/stdlib/units/core.el:377` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/core.el#L377)

返回以指定同量纲单位表示的量。

```el-signature
fn inUnit(unit: Unit): Value
```

**返回类型**：[`Value`](../../types.md#api-5b4943063adb14dc546e)

### 示例：使用示例

```el
import { Quantity, centimetre, metre } from "el:units/"
import /^operator / from "el:units/"
let length: Quantity<element: Number> = Number(125) * centimetre
let converted = length.inUnit(metre)
```

## Quantity.standardText {#api-4ac6cde63fa13cc83ff3}

源码：`src/stdlib/units/core.el:438` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/core.el#L438)

以基准单位显示中心和误差界，也可显式选择输出单位。

```el-signature
fn standardText(): Text
```

**返回类型**：[`Text`](../text/text.md#api-6116e54b075df026a90a)

### 示例：使用示例

```el
import { Quantity, centimetre } from "el:units/"
import /^operator / from "el:units/"
let length: Quantity<element: Number> = Number(125) * centimetre
let text = length.standardText()
```
