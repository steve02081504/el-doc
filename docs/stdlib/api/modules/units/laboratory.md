# units/laboratory.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/units.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 实验室常量 {#api-83fb041388a0595b5e61}

源码：`src/stdlib/units/laboratory.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L1)

实验中心参考值、标准不确定度和精确导出关系。

## electronvolt {#api-63dc6f1929648a03c447}

源码：`src/stdlib/units/laboratory.el:21` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L21)

电子伏特，精确等于 1.602176634 × 10⁻¹⁹ 焦耳。

```el-signature
@quantityDimension(numerator: @[MassDimension, LengthDimension, LengthDimension], denominator: @[DurationDimension, DurationDimension])
export let electronvolt = defineUnit("electronvolt", joule, 1.602176634e-19, "eV")
```

### 示例：使用示例

```el
import { electronvolt } from "el:units/"
let value = electronvolt
```

## electronMassStandardUncertainty {#api-a530a4a8619a509374b2}

源码：`src/stdlib/units/laboratory.el:31` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L31)

电子质量的标准不确定度，以一个标准差表示。

```el-signature
export let electronMassStandardUncertainty = 2.8e-40 * kilogram
```

### 示例：使用示例

```el
import { electronMassStandardUncertainty } from "el:units/"
let value = electronMassStandardUncertainty
```

## electronMass {#api-1fee048d090370a89429}

源码：`src/stdlib/units/laboratory.el:40` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L40)

电子质量的中心参考值。

```el-signature
export let electronMass = correlatedMeasurement(9.1093837139e-31 * kilogram, UncertaintySource("electronMass", kilogram, electronMassStandardUncertainty))
```

### 示例：使用示例

```el
import { electronMass } from "el:units/"
let value = electronMass
```

## protonMassStandardUncertainty {#api-c38af6c5a892a7c553a5}

源码：`src/stdlib/units/laboratory.el:49` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L49)

质子质量的标准不确定度，以一个标准差表示。

```el-signature
export let protonMassStandardUncertainty = 5.2e-37 * kilogram
```

### 示例：使用示例

```el
import { protonMassStandardUncertainty } from "el:units/"
let value = protonMassStandardUncertainty
```

## protonMass {#api-b0867cfddf3df0f25be3}

源码：`src/stdlib/units/laboratory.el:58` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L58)

质子质量的中心参考值。

```el-signature
export let protonMass = correlatedMeasurement(1.67262192595e-27 * kilogram, UncertaintySource("protonMass", kilogram, protonMassStandardUncertainty))
```

### 示例：使用示例

```el
import { protonMass } from "el:units/"
let value = protonMass
```

## neutronMassStandardUncertainty {#api-e9b32e31057aa5ac7e7c}

源码：`src/stdlib/units/laboratory.el:67` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L67)

中子质量的标准不确定度，以一个标准差表示。

```el-signature
export let neutronMassStandardUncertainty = 8.5e-37 * kilogram
```

### 示例：使用示例

```el
import { neutronMassStandardUncertainty } from "el:units/"
let value = neutronMassStandardUncertainty
```

## neutronMass {#api-9b86ac228b02bb5897e4}

源码：`src/stdlib/units/laboratory.el:76` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L76)

中子质量的中心参考值。

```el-signature
export let neutronMass = correlatedMeasurement(1.67492750056e-27 * kilogram, UncertaintySource("neutronMass", kilogram, neutronMassStandardUncertainty))
```

### 示例：使用示例

```el
import { neutronMass } from "el:units/"
let value = neutronMass
```

## atomicMassConstantStandardUncertainty {#api-fb432911d058df37bd02}

源码：`src/stdlib/units/laboratory.el:85` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L85)

原子质量常量的标准不确定度，以一个标准差表示。

```el-signature
export let atomicMassConstantStandardUncertainty = 5.2e-37 * kilogram
```

### 示例：使用示例

```el
import { atomicMassConstantStandardUncertainty } from "el:units/"
let value = atomicMassConstantStandardUncertainty
```

## atomicMassConstant {#api-218575b2b2590a31e0f1}

源码：`src/stdlib/units/laboratory.el:94` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L94)

原子质量常量的中心参考值。

```el-signature
export let atomicMassConstant = correlatedMeasurement(1.66053906892e-27 * kilogram, UncertaintySource("atomicMassConstant", kilogram, atomicMassConstantStandardUncertainty))
```

### 示例：使用示例

```el
import { atomicMassConstant } from "el:units/"
let value = atomicMassConstant
```

## fineStructureConstantStandardUncertainty {#api-46b18134f230bb649f54}

源码：`src/stdlib/units/laboratory.el:103` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L103)

精细结构常量的标准不确定度，以一个标准差表示。

```el-signature
export let fineStructureConstantStandardUncertainty = 1.1e-12 * one
```

### 示例：使用示例

```el
import { fineStructureConstantStandardUncertainty } from "el:units/"
let value = fineStructureConstantStandardUncertainty
```

## fineStructureConstant {#api-c4a3ef28c891d7519bcf}

源码：`src/stdlib/units/laboratory.el:112` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L112)

精细结构常量的中心参考值。

```el-signature
export let fineStructureConstant = correlatedMeasurement(7.2973525643e-3 * one, UncertaintySource("fineStructureConstant", one, fineStructureConstantStandardUncertainty))
```

### 示例：使用示例

```el
import { fineStructureConstant } from "el:units/"
let value = fineStructureConstant
```

## bohrRadiusStandardUncertainty {#api-042ecf59a3fbe0274f1d}

源码：`src/stdlib/units/laboratory.el:121` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L121)

玻尔半径的标准不确定度，以一个标准差表示。

```el-signature
export let bohrRadiusStandardUncertainty = 8.2e-21 * metre
```

### 示例：使用示例

```el
import { bohrRadiusStandardUncertainty } from "el:units/"
let value = bohrRadiusStandardUncertainty
```

## bohrRadius {#api-09dae4f6ba8de23d2053}

源码：`src/stdlib/units/laboratory.el:130` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L130)

玻尔半径的中心参考值。

```el-signature
export let bohrRadius = correlatedMeasurement(5.29177210544e-11 * metre, UncertaintySource("bohrRadius", metre, bohrRadiusStandardUncertainty))
```

### 示例：使用示例

```el
import { bohrRadius } from "el:units/"
let value = bohrRadius
```

## rydbergConstantStandardUncertainty {#api-5132990bb0667abf6b43}

源码：`src/stdlib/units/laboratory.el:139` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L139)

里德伯常量的标准不确定度，以一个标准差表示。

```el-signature
export let rydbergConstantStandardUncertainty = 0.000012 * (one / metre)
```

### 示例：使用示例

```el
import { rydbergConstantStandardUncertainty } from "el:units/"
let value = rydbergConstantStandardUncertainty
```

## rydbergConstant {#api-8395f7b805f70a4109bb}

源码：`src/stdlib/units/laboratory.el:148` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L148)

里德伯常量的中心参考值。

```el-signature
export let rydbergConstant = correlatedMeasurement(10973731.568157 * (one / metre), UncertaintySource("rydbergConstant", (one / metre), rydbergConstantStandardUncertainty))
```

### 示例：使用示例

```el
import { rydbergConstant } from "el:units/"
let value = rydbergConstant
```

## hartreeEnergyStandardUncertainty {#api-cd04838e72dbb6e1f68c}

源码：`src/stdlib/units/laboratory.el:157` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L157)

哈特里能量的标准不确定度，以一个标准差表示。

```el-signature
export let hartreeEnergyStandardUncertainty = 4.8e-30 * joule
```

### 示例：使用示例

```el
import { hartreeEnergyStandardUncertainty } from "el:units/"
let value = hartreeEnergyStandardUncertainty
```

## hartreeEnergy {#api-b60b00e3aa7560740590}

源码：`src/stdlib/units/laboratory.el:166` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L166)

哈特里能量的中心参考值。

```el-signature
export let hartreeEnergy = correlatedMeasurement(4.3597447222060e-18 * joule, UncertaintySource("hartreeEnergy", joule, hartreeEnergyStandardUncertainty))
```

### 示例：使用示例

```el
import { hartreeEnergy } from "el:units/"
let value = hartreeEnergy
```

## vacuumElectricPermittivityStandardUncertainty {#api-f928712dd7bf8ed5a3e5}

源码：`src/stdlib/units/laboratory.el:175` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L175)

真空介电常量的标准不确定度，以一个标准差表示。

```el-signature
export let vacuumElectricPermittivityStandardUncertainty = 1.4e-21 * (farad / metre)
```

### 示例：使用示例

```el
import { vacuumElectricPermittivityStandardUncertainty } from "el:units/"
let value = vacuumElectricPermittivityStandardUncertainty
```

## vacuumElectricPermittivity {#api-cc727ed99670de84eff1}

源码：`src/stdlib/units/laboratory.el:184` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L184)

真空介电常量的中心参考值。

```el-signature
export let vacuumElectricPermittivity = correlatedMeasurement(8.8541878188e-12 * (farad / metre), UncertaintySource("vacuumElectricPermittivity", (farad / metre), vacuumElectricPermittivityStandardUncertainty))
```

### 示例：使用示例

```el
import { vacuumElectricPermittivity } from "el:units/"
let value = vacuumElectricPermittivity
```

## vacuumMagneticPermeabilityStandardUncertainty {#api-f859ae9181e98d23acb4}

源码：`src/stdlib/units/laboratory.el:193` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L193)

真空磁导率的标准不确定度，以一个标准差表示。

```el-signature
export let vacuumMagneticPermeabilityStandardUncertainty = 2.0e-16 * (newton / (ampere ^ 2))
```

### 示例：使用示例

```el
import { vacuumMagneticPermeabilityStandardUncertainty } from "el:units/"
let value = vacuumMagneticPermeabilityStandardUncertainty
```

## vacuumMagneticPermeability {#api-264fa10cf49093be2e97}

源码：`src/stdlib/units/laboratory.el:202` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L202)

真空磁导率的中心参考值。

```el-signature
export let vacuumMagneticPermeability = correlatedMeasurement(1.25663706127e-6 * (newton / (ampere ^ 2)), UncertaintySource("vacuumMagneticPermeability", (newton / (ampere ^ 2)), vacuumMagneticPermeabilityStandardUncertainty))
```

### 示例：使用示例

```el
import { vacuumMagneticPermeability } from "el:units/"
let value = vacuumMagneticPermeability
```

## vonKlitzingConstant {#api-15d26fb433a2e854eb6f}

源码：`src/stdlib/units/laboratory.el:211` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L211)

冯克利青常量 h/e²，精确导出值。

```el-signature
export let vonKlitzingConstant = planckConstant / (elementaryCharge ^ 2)
```

### 示例：使用示例

```el
import { vonKlitzingConstant } from "el:units/"
let value = vonKlitzingConstant
```

## magneticFluxQuantum {#api-eff093474e8a8e4445c8}

源码：`src/stdlib/units/laboratory.el:220` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L220)

磁通量子 h/(2e)，精确导出值。

```el-signature
export let magneticFluxQuantum = planckConstant / (2 * elementaryCharge)
```

### 示例：使用示例

```el
import { magneticFluxQuantum } from "el:units/"
let value = magneticFluxQuantum
```

## josephsonConstant {#api-710d931251ade76fabe6}

源码：`src/stdlib/units/laboratory.el:229` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L229)

约瑟夫森常量 2e/h，精确导出值。

```el-signature
export let josephsonConstant = 2 * elementaryCharge / planckConstant
```

### 示例：使用示例

```el
import { josephsonConstant } from "el:units/"
let value = josephsonConstant
```

## conductanceQuantum {#api-cb48d3c373198c7d352c}

源码：`src/stdlib/units/laboratory.el:238` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L238)

电导量子 2e²/h，精确导出值。

```el-signature
export let conductanceQuantum = 2 * (elementaryCharge ^ 2) / planckConstant
```

### 示例：使用示例

```el
import { conductanceQuantum } from "el:units/"
let value = conductanceQuantum
```

## secondRadiationConstant {#api-959e015dfecfa7e7f86e}

源码：`src/stdlib/units/laboratory.el:247` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L247)

第二辐射常量 hc/k，精确导出值。

```el-signature
export let secondRadiationConstant = planckConstant * speedOfLight / boltzmannConstant
```

### 示例：使用示例

```el
import { secondRadiationConstant } from "el:units/"
let value = secondRadiationConstant
```

## stefanBoltzmannConstant {#api-357002d8bd6fe84b3b34}

源码：`src/stdlib/units/laboratory.el:256` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/laboratory.el#L256)

斯忒藩–玻尔兹曼常量，精确导出值。

```el-signature
export let stefanBoltzmannConstant = 2 * (pi ^ 5) * (boltzmannConstant ^ 4) / (15 * (planckConstant ^ 3) * (speedOfLight ^ 2))
```

### 示例：合并两个相同辐射面的系数

```el
import { stefanBoltzmannConstant } from "el:units/laboratory.el"
let combinedCoefficient = 2 * stefanBoltzmannConstant
```
