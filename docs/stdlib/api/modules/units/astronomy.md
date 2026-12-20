# units/astronomy.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/units.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 天文与大地测量常量 {#api-ac64169817b332891cf8}

源码：`src/stdlib/units/astronomy.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/astronomy.el#L1)

精确天文单位、太阳和行星的名义换算值、地球参考椭球参数。

## astronomicalUnit {#api-ecf65166a6a640d3ade9}

源码：`src/stdlib/units/astronomy.el:21` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/astronomy.el#L21)

天文单位 au，精确等于 149597870700 米。

```el-signature
@quantityDimension(numerator: @[LengthDimension])
export let astronomicalUnit = defineUnit("astronomicalUnit", metre, 149597870700, "au")
```

### 示例：用法

```el
import { astronomicalUnit, metre } from "el:units/"
import /^operator / from "el:units/"
let metresPerAu = astronomicalUnit.ratioTo(metre)
```

## julianYear {#api-c7391f3d722372356bd8}

源码：`src/stdlib/units/astronomy.el:32` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/astronomy.el#L32)

儒略年 a，精确等于 365.25 天，适用于天文历时。

```el-signature
@quantityDimension(numerator: @[DurationDimension])
export let julianYear = defineUnit("julianYear", day, 365.25, "a")
```

### 示例：用法

```el
import { julianYear, second } from "el:units/"
import /^operator / from "el:units/"
let secondsPerJulianYear = julianYear.ratioTo(second)
```

## julianCentury {#api-31b2c7797d04945cfc8d}

源码：`src/stdlib/units/astronomy.el:43` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/astronomy.el#L43)

儒略世纪，精确等于 100 儒略年。

```el-signature
@quantityDimension(numerator: @[DurationDimension])
export let julianCentury = defineUnit("julianCentury", julianYear, 100, "cy")
```

### 示例：用法

```el
import { julianCentury, day } from "el:units/"
import /^operator / from "el:units/"
let daysPerCentury = julianCentury.ratioTo(day)
```

## lightYear {#api-9bfaf34f4ad32d610d08}

源码：`src/stdlib/units/astronomy.el:54` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/astronomy.el#L54)

光年 ly，是真空中的光在一个儒略年内走过的精确距离。

```el-signature
@quantityDimension(numerator: @[LengthDimension])
export let lightYear = defineUnit("lightYear", metre, exactDimensionlessNumber(speedOfLight * (1 * julianYear) / metre), "ly")
```

### 示例：用法

```el
import { lightYear, kilometre } from "el:units/"
import /^operator / from "el:units/"
let kilometresPerLightYear = lightYear.ratioTo(kilometre)
```

## parsec {#api-81dd97c7f76adbbe8704}

源码：`src/stdlib/units/astronomy.el:64` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/astronomy.el#L64)

秒差距，精确等于 (648000/π) au。

```el-signature
@quantityDimension(numerator: @[LengthDimension])
export let parsec = defineUnit("parsec", astronomicalUnit, 648000 / pi, "pc")
```

### 示例：表示相距三个秒差距的距离

```el
import { parsec } from "el:units/astronomy.el"
let distance = 3 * parsec
```

## nominalSolarRadius {#api-5b3a589d24b1f173956b}

源码：`src/stdlib/units/astronomy.el:76` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/astronomy.el#L76)

太阳名义半径 R☉ᴺ。

```el-signature
export let nominalSolarRadius = 695700000 * metre
```

### 示例：用法

```el
import { nominalSolarRadius, metre } from "el:units/"
let reference = nominalSolarRadius.inUnit(metre)
```

## nominalSolarIrradiance {#api-3dc912d23570e7b1f48e}

源码：`src/stdlib/units/astronomy.el:86` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/astronomy.el#L86)

在 1 au 处的太阳名义总辐照度。

```el-signature
export let nominalSolarIrradiance = 1361 * (watt / (metre ^ 2))
```

### 示例：用法

```el
import { nominalSolarIrradiance, watt, metre } from "el:units/"
import /^operator / from "el:units/"
let reference = nominalSolarIrradiance.inUnit(watt / (metre ^ 2))
```

## nominalSolarLuminosity {#api-20356bc4ea5dfcb9288b}

源码：`src/stdlib/units/astronomy.el:95` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/astronomy.el#L95)

太阳名义光度 L☉ᴺ。

```el-signature
export let nominalSolarLuminosity = 3.828e26 * watt
```

### 示例：用法

```el
import { nominalSolarLuminosity, watt } from "el:units/"
let reference = nominalSolarLuminosity.inUnit(watt)
```

## nominalSolarEffectiveTemperature {#api-905f3d5fbb7d96414f20}

源码：`src/stdlib/units/astronomy.el:104` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/astronomy.el#L104)

太阳名义有效温度，坐标从绝对零度起算。

```el-signature
export let nominalSolarEffectiveTemperature = 5772 * kelvinDifference
```

### 示例：用法

```el
import { nominalSolarEffectiveTemperature, kelvinDifference } from "el:units/"
let reference = nominalSolarEffectiveTemperature.inUnit(kelvinDifference)
```

## nominalSolarMassParameter {#api-a36cd1e8d01d8af948c3}

源码：`src/stdlib/units/astronomy.el:114` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/astronomy.el#L114)

太阳名义引力参数 (GM)☉ᴺ。

```el-signature
export let nominalSolarMassParameter = 1.3271244e20 * gravityParameterUnit
```

### 示例：用法

```el
import { nominalSolarMassParameter, metre, second } from "el:units/"
import /^operator / from "el:units/"
let reference = nominalSolarMassParameter.inUnit((metre ^ 3) / (second ^ 2))
```

## nominalEarthEquatorialRadius {#api-189649c915219452bf75}

源码：`src/stdlib/units/astronomy.el:123` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/astronomy.el#L123)

地球名义赤道半径，用于天文换算。

```el-signature
export let nominalEarthEquatorialRadius = 6378100 * metre
```

### 示例：用法

```el
import { nominalEarthEquatorialRadius, metre } from "el:units/"
let reference = nominalEarthEquatorialRadius.inUnit(metre)
```

## nominalEarthPolarRadius {#api-2932367a5907a98ddff9}

源码：`src/stdlib/units/astronomy.el:132` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/astronomy.el#L132)

地球名义极半径，用于天文换算。

```el-signature
export let nominalEarthPolarRadius = 6356800 * metre
```

### 示例：用法

```el
import { nominalEarthPolarRadius, metre } from "el:units/"
let reference = nominalEarthPolarRadius.inUnit(metre)
```

## nominalEarthMassParameter {#api-2b34bf54d377b8a4c754}

源码：`src/stdlib/units/astronomy.el:142` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/astronomy.el#L142)

地球名义引力参数 (GM)⊕ᴺ。

```el-signature
export let nominalEarthMassParameter = 3.986004e14 * gravityParameterUnit
```

### 示例：用法

```el
import { nominalEarthMassParameter, metre, second } from "el:units/"
import /^operator / from "el:units/"
let reference = nominalEarthMassParameter.inUnit((metre ^ 3) / (second ^ 2))
```

## nominalJupiterEquatorialRadius {#api-4bef0f8978efd7cba2ec}

源码：`src/stdlib/units/astronomy.el:151` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/astronomy.el#L151)

木星名义赤道半径。

```el-signature
export let nominalJupiterEquatorialRadius = 71492000 * metre
```

### 示例：用法

```el
import { nominalJupiterEquatorialRadius, metre } from "el:units/"
let reference = nominalJupiterEquatorialRadius.inUnit(metre)
```

## nominalJupiterPolarRadius {#api-e4b5a3042d6296cfaec8}

源码：`src/stdlib/units/astronomy.el:160` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/astronomy.el#L160)

木星名义极半径。

```el-signature
export let nominalJupiterPolarRadius = 66854000 * metre
```

### 示例：用法

```el
import { nominalJupiterPolarRadius, metre } from "el:units/"
let reference = nominalJupiterPolarRadius.inUnit(metre)
```

## nominalJupiterMassParameter {#api-699977f62b0496a4baab}

源码：`src/stdlib/units/astronomy.el:170` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/astronomy.el#L170)

木星名义引力参数 (GM)♃ᴺ。

```el-signature
export let nominalJupiterMassParameter = 1.2668653e17 * gravityParameterUnit
```

### 示例：用法

```el
import { nominalJupiterMassParameter, metre, second } from "el:units/"
import /^operator / from "el:units/"
let reference = nominalJupiterMassParameter.inUnit((metre ^ 3) / (second ^ 2))
```

## wgs84InverseFlattening {#api-3cefda7b18326ac9f493}

源码：`src/stdlib/units/astronomy.el:179` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/astronomy.el#L179)

WGS 84 参考椭球的逆扁率 1/f，精确等于 298.257223563。

```el-signature
export let wgs84InverseFlattening = 298.257223563
```

### 示例：用法

```el
import { wgs84InverseFlattening } from "el:units/"
let flattening = 1 / wgs84InverseFlattening
```

## wgs84Flattening {#api-db3e67a2b4e09e6c4bce}

源码：`src/stdlib/units/astronomy.el:188` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/astronomy.el#L188)

WGS 84 参考椭球的扁率 f = (a − b)/a。

```el-signature
export let wgs84Flattening = 1 / wgs84InverseFlattening
```

### 示例：用法

```el
import { wgs84Flattening } from "el:units/"
let axisRatio = 1 - wgs84Flattening
```

## wgs84SemiMajorAxis {#api-3bb7bb6ab6977046e204}

源码：`src/stdlib/units/astronomy.el:197` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/astronomy.el#L197)

WGS 84 参考椭球的长半轴，也即赤道半径。

```el-signature
export let wgs84SemiMajorAxis = 6378137 * metre
```

### 示例：用法

```el
import { wgs84SemiMajorAxis, metre } from "el:units/"
let reference = wgs84SemiMajorAxis.inUnit(metre)
```

## wgs84SemiMinorAxis {#api-7ab9071d414471d91370}

源码：`src/stdlib/units/astronomy.el:206` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/astronomy.el#L206)

由长半轴和扁率推导的 WGS 84 参考椭球短半轴。

```el-signature
export let wgs84SemiMinorAxis = wgs84SemiMajorAxis * (1 - wgs84Flattening)
```

### 示例：用法

```el
import { wgs84SemiMinorAxis, metre } from "el:units/"
let reference = wgs84SemiMinorAxis.inUnit(metre)
```

## wgs84AngularVelocity {#api-b918e48eba0a5bc2f969}

源码：`src/stdlib/units/astronomy.el:216` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/astronomy.el#L216)

WGS 84 规定的地球名义平均角速度，以弧度每秒计。

```el-signature
export let wgs84AngularVelocity = 7.292115e-5 * (one / second)
```

### 示例：用法

```el
import { wgs84AngularVelocity, one, second } from "el:units/"
import /^operator / from "el:units/"
let reference = wgs84AngularVelocity.inUnit(one / second)
```

## wgs84MassParameter {#api-2b11fd986f89f1344e63}

源码：`src/stdlib/units/astronomy.el:226` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/astronomy.el#L226)

WGS 84 定义的地球引力参数，包含大气的质量贡献。

```el-signature
export let wgs84MassParameter = 3.986004418e14 * gravityParameterUnit
```

### 示例：用法

```el
import { wgs84MassParameter, metre, second } from "el:units/"
import /^operator / from "el:units/"
let reference = wgs84MassParameter.inUnit((metre ^ 3) / (second ^ 2))
```
