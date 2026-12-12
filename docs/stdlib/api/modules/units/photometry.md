# units/photometry.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/units.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 光度量 {#api-95b07756b7d3bd4f7670}

源码：`src/stdlib/units/photometry.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/photometry.el#L1)

以不同类型表示光通量和照度，防止把光源总出光量当作表面的照度。

## LuminousFlux {#api-468c9e7b41f06632c0b5}

源码：`src/stdlib/units/photometry.el:22` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/photometry.el#L22)

光通量，以流明为表示单位。坎德拉表示光强，不是光通量。

```el-signature
@assign(mode: "copy")
@quantityDimension(numerator: @[LuminosityDimension])
@quantityLiteral(suffixes: @["lm", "lumen"])
export class LuminousFlux
```

**参数**：lumens 流明数值。

### 示例：创建光通量

```el
import { LuminousFlux } from "el:units/"
const flux: LuminousFlux = 800lm
```

## Illuminance {#api-5cb1e8d1bb54c14bbd75}

源码：`src/stdlib/units/photometry.el:43` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/photometry.el#L43)

照度，以勒克斯为表示单位。同类相除得到无量纲数值。

```el-signature
@assign(mode: "copy")
@quantityDimension(numerator: @[LuminosityDimension], denominator: @[LengthDimension, LengthDimension])
@quantityLiteral(suffixes: @["lx", "lux"])
export class Illuminance
```

**参数**：lux 勒克斯数值。

### 示例：计算照度占比

```el
import { Illuminance } from "el:units/"
const light: Illuminance = 180lux
const fraction: Number = light / (light + 180lux)
```
