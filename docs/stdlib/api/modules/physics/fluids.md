# physics/fluids.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/physics.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 流体力学 {#api-4a98873490cd4170194b}

源码：`src/stdlib/physics/fluids.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/physics/fluids.el#L1)



## hydrostaticPressureIncrease {#api-742dc7781ae13bc8c667}

源码：`src/stdlib/physics/fluids.el:36` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/physics/fluids.el#L36)

计算均匀流体中深度造成的静水压力增量。

```el-signature
export fn hydrostaticPressureIncrease(density, gravityMagnitude, depth)
```

**参数**：density 可转换为千克每立方米的有限非负密度。

**参数**：gravityMagnitude 可转换为米每平方秒的有限非负重力加速度大小。

**参数**：depth 可转换为米的有限非负深度。

**返回值**：以帕斯卡表示的压力增量。

**失败与异常**：输入非有限、为负或单位不兼容时抛出异常。

### 示例：计算压力增量

```el
import { kilogram, metre, second } from "el:units/"
import /^operator / from "el:units/"
import { hydrostaticPressureIncrease } from "el:physics/"
let increase = hydrostaticPressureIncrease((1000kilogram / (metre ^ 3)), (9.81metre / (second ^ 2)), 2metre)
```

## hydrostaticAbsolutePressure {#api-64050a79534f3d1f4379}

源码：`src/stdlib/physics/fluids.el:58` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/physics/fluids.el#L58)

将表面压力与静水压力增量相加，计算绝对压力。

```el-signature
export fn hydrostaticAbsolutePressure(surfacePressure, density, gravityMagnitude, depth)
```

**参数**：surfacePressure 可转换为帕斯卡的有限非负表面压力。

**参数**：density 可转换为千克每立方米的有限非负密度。

**参数**：gravityMagnitude 可转换为米每平方秒的有限非负重力加速度大小。

**参数**：depth 可转换为米的有限非负深度。

**返回值**：以帕斯卡表示的绝对压力。

**失败与异常**：输入非有限、为负或单位不兼容时抛出异常。

### 示例：计算绝对压力

```el
import { kilogram, metre, pascal, second } from "el:units/"
import /^operator / from "el:units/"
import { hydrostaticAbsolutePressure } from "el:physics/"
let pressure = hydrostaticAbsolutePressure(100000pascal, (1000kilogram / (metre ^ 3)), (9.81metre / (second ^ 2)), 2metre)
```
