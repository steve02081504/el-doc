# units/constants.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/units.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 物理常量 {#api-b08488aa488b77cc2981}

源码：`src/stdlib/units/constants.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/constants.el#L1)

提供带 SI 单位的定义值、约定值、实验参考值与可细化的公式值。

## speedOfLight {#api-76f2c5e19bdde6e081ee}

源码：`src/stdlib/units/constants.el:17` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/constants.el#L17)

真空光速，SI 精确定义值。

```el-signature
export let speedOfLight = 299792458 * (metre / second)
```

### 示例：使用示例

```el
import { speedOfLight } from "el:units/"
let value = speedOfLight
```

## caesiumHyperfineFrequency {#api-a5a9d6237a3b3b1d0793}

源码：`src/stdlib/units/constants.el:25` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/constants.el#L25)

铯 133 超精细跃迁频率，SI 精确定义值。

```el-signature
export let caesiumHyperfineFrequency = 9192631770 * (one / second)
```

### 示例：使用示例

```el
import { caesiumHyperfineFrequency } from "el:units/"
let value = caesiumHyperfineFrequency
```

## planckConstant {#api-939796812e96ce99913b}

源码：`src/stdlib/units/constants.el:33` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/constants.el#L33)

普朗克常量，SI 精确定义值。

```el-signature
export let planckConstant = 6.62607015e-34 * (joule * second)
```

### 示例：使用示例

```el
import { planckConstant } from "el:units/"
let value = planckConstant
```

## elementaryCharge {#api-30fee31dce69ed3e9ce8}

源码：`src/stdlib/units/constants.el:41` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/constants.el#L41)

元电荷，SI 精确定义值。

```el-signature
export let elementaryCharge = 1.602176634e-19 * coulomb
```

### 示例：使用示例

```el
import { elementaryCharge } from "el:units/"
let value = elementaryCharge
```

## boltzmannConstant {#api-321378b0e34b16b1b8e1}

源码：`src/stdlib/units/constants.el:49` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/constants.el#L49)

玻尔兹曼常量，SI 精确定义值。

```el-signature
export let boltzmannConstant = 1.380649e-23 * (joule / kelvinDifference)
```

### 示例：使用示例

```el
import { boltzmannConstant } from "el:units/"
let value = boltzmannConstant
```

## avogadroConstant {#api-b45b6024ed33858d45cc}

源码：`src/stdlib/units/constants.el:57` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/constants.el#L57)

阿伏伽德罗常量，SI 精确定义值。

```el-signature
export let avogadroConstant = 6.02214076e23 * (one / mole)
```

### 示例：使用示例

```el
import { avogadroConstant } from "el:units/"
let value = avogadroConstant
```

## luminousEfficacyConstant {#api-c0549c6afafeb0f304f2}

源码：`src/stdlib/units/constants.el:66` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/constants.el#L66)

540 THz 单色辐射的发光效能定义值。

```el-signature
export let luminousEfficacyConstant = 683 * (candela / watt)
```

### 示例：使用示例

```el
import { luminousEfficacyConstant } from "el:units/"
let value = luminousEfficacyConstant
```

## standardGravity {#api-c3844b3c010ca0981645}

源码：`src/stdlib/units/constants.el:75` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/constants.el#L75)

标准重力加速度，约定值。

```el-signature
export let standardGravity = 9.80665 * (metre / (second ^ 2))
```

### 示例：使用示例

```el
import { standardGravity } from "el:units/"
let value = standardGravity
```

## standardAtmosphericPressure {#api-4199324f103c007e8960}

源码：`src/stdlib/units/constants.el:83` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/constants.el#L83)

标准大气压，约定值。

```el-signature
export let standardAtmosphericPressure = 101325 * pascal
```

### 示例：使用示例

```el
import { standardAtmosphericPressure } from "el:units/"
let value = standardAtmosphericPressure
```

## standardStatePressure {#api-41d18e7b15eac5bf2f2a}

源码：`src/stdlib/units/constants.el:91` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/constants.el#L91)

标准态压力，约定值。

```el-signature
export let standardStatePressure = 100000 * pascal
```

### 示例：使用示例

```el
import { standardStatePressure } from "el:units/"
let value = standardStatePressure
```

## molarGasConstant {#api-030bb23bbb4fb15123d1}

源码：`src/stdlib/units/constants.el:99` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/constants.el#L99)

摩尔气体常量，SI 定义值的精确乘积。

```el-signature
export let molarGasConstant = avogadroConstant * boltzmannConstant
```

### 示例：使用示例

```el
import { molarGasConstant } from "el:units/"
let value = molarGasConstant
```

## faradayConstant {#api-9d25c2ba30884cc53df7}

源码：`src/stdlib/units/constants.el:107` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/constants.el#L107)

法拉第常量，SI 定义值的精确乘积。

```el-signature
export let faradayConstant = avogadroConstant * elementaryCharge
```

### 示例：使用示例

```el
import { faradayConstant } from "el:units/"
let value = faradayConstant
```

## idealGasMolarVolumeAtSTP {#api-cce28fb5b88ae1ff3757}

源码：`src/stdlib/units/constants.el:116` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/constants.el#L116)

273.15 K、100 kPa 下理想气体的摩尔体积。

```el-signature
export let idealGasMolarVolumeAtSTP = molarGasConstant * (273.15 * kelvinDifference) / standardStatePressure
```

### 示例：使用示例

```el
import { idealGasMolarVolumeAtSTP } from "el:units/"
let value = idealGasMolarVolumeAtSTP
```

## gravitationalConstantStandardUncertainty {#api-2b71bd006bb4d8f48075}

源码：`src/stdlib/units/constants.el:126` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/constants.el#L126)

引力常量的标准不确定度，以一个标准差表示。

```el-signature
export let gravitationalConstantStandardUncertainty = 1.5e-15 * gravitationUnit
```

### 示例：使用示例

```el
import { gravitationalConstantStandardUncertainty } from "el:units/"
let value = gravitationalConstantStandardUncertainty
```

## gravitationalConstant {#api-8b8a1c84c0269fae6965}

源码：`src/stdlib/units/constants.el:135` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/constants.el#L135)

牛顿引力常量的中心参考值。

```el-signature
export let gravitationalConstant = correlatedMeasurement(6.67430e-11 * gravitationUnit, UncertaintySource("gravitationalConstant", gravitationUnit, gravitationalConstantStandardUncertainty))
```

### 示例：使用示例

```el
import { gravitationalConstant } from "el:units/"
let value = gravitationalConstant
```

## reducedPlanckConstant {#api-81bcf4845d0d99b9f976}

源码：`src/stdlib/units/constants.el:144` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/constants.el#L144)

约化普朗克常量。

```el-signature
export let reducedPlanckConstant = planckConstant / (2 * pi)
```

### 示例：表示两倍约化普朗克常量的作用量

```el
import { reducedPlanckConstant } from "el:units/constants.el"
let action = 2 * reducedPlanckConstant
```

## planckLength {#api-cc47984375d67cecd3ff}

源码：`src/stdlib/units/constants.el:153` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/constants.el#L153)

普朗克长度。

```el-signature
export let planckLength = sqrt(reducedPlanckConstant * gravitationalConstant / (speedOfLight ^ 3))
```

### 示例：表示两个普朗克长度

```el
import { planckLength } from "el:units/constants.el"
let length = 2 * planckLength
```

## planckTime {#api-dc703507e5e70e944646}

源码：`src/stdlib/units/constants.el:162` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/constants.el#L162)

普朗克时间。

```el-signature
export let planckTime = planckLength / speedOfLight
```

### 示例：表示十个普朗克时间

```el
import { planckTime } from "el:units/constants.el"
let duration = 10 * planckTime
```

## planckMass {#api-7239dff84a0c4aa3b25d}

源码：`src/stdlib/units/constants.el:171` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/constants.el#L171)

普朗克质量。

```el-signature
export let planckMass = sqrt(reducedPlanckConstant * speedOfLight / gravitationalConstant)
```

**类型**：`sqrt`

未解析：`sqrt`

### 示例：表示两个普朗克质量

```el
import { planckMass } from "el:units/constants.el"
let mass = 2 * planckMass
```

## planckTemperature {#api-47ccbecdda2cd207bf67}

源码：`src/stdlib/units/constants.el:180` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/constants.el#L180)

普朗克温度。

```el-signature
export let planckTemperature = planckMass * (speedOfLight ^ 2) / boltzmannConstant
```

### 示例：取普朗克温度的一半

```el
import { planckTemperature } from "el:units/constants.el"
let temperature = planckTemperature / 2
```
