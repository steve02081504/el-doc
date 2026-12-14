# physics/mechanics.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/physics.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 力学 {#api-f54e89e86f3d71f99217}

源码：`src/stdlib/physics/mechanics.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/physics/mechanics.el#L1)



## acceleration {#api-9d7415d27b0457c5abb2}

源码：`src/stdlib/physics/mechanics.el:33` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/physics/mechanics.el#L33)

根据力和质量计算加速度。

```el-signature
export fn acceleration(force, mass)
```

**参数**：force 可转换为牛顿的力，支持相应的量向量。

**参数**：mass 可转换为千克的有限正质量。

**返回值**：力除以质量得到的加速度。

**失败与异常**：质量非有限或非正、单位不兼容，或底层量运算失败时抛出异常。

### 示例：计算加速度

```el
import { kilogram, newton } from "el:units/"
import /^operator / from "el:units/"
import { acceleration } from "el:physics/"
let result = acceleration(10newton, 2kilogram)
```

<span id="api-1cdfa33c1cfb7d1e35c8"></span>

## constantForceImpulse~timeDiff {#api-89e259cacb466ab822f4}

源码：`src/stdlib/physics/mechanics.el:58` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/physics/mechanics.el#L58)

用时间差计算恒力产生的冲量。

```el-signature
export fn constantForceImpulse(force, duration: TimeDiff)
```

**参数**：force 可转换为牛顿的力，支持相应的量向量。

**参数**：duration 非负的时间差，以其总秒数计算。

**返回值**：力与持续时间的乘积。

**失败与异常**：时间差不能换算为总秒数、持续时间为负、单位不兼容，或底层量运算失败时抛出异常。

### 示例：使用时间差

```el
import { newton } from "el:units/"
import { TimeDiff } from "el:time/"
import /^operator / from "el:units/"
import { constantForceImpulse } from "el:physics/"
let result = constantForceImpulse(3newton, TimeDiff())
```

## constantForceImpulse~quantity {#api-d5b5a225382b9ba19b7a}

源码：`src/stdlib/physics/mechanics.el:72` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/physics/mechanics.el#L72)

用时间量计算恒力产生的冲量。

```el-signature
export fn constantForceImpulse(force, duration)
```

**参数**：force 可转换为牛顿的力，支持相应的量向量。

**参数**：duration 可转换为秒的有限非负时间量。

**返回值**：力与持续时间的乘积。

**失败与异常**：持续时间非有限或为负、单位不兼容，或底层量运算失败时抛出异常。

### 示例：使用时间量

```el
import { newton, second } from "el:units/"
import /^operator / from "el:units/"
import { constantForceImpulse } from "el:physics/"
let result = constantForceImpulse(3newton, 2second)
```
