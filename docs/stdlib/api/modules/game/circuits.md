# game/circuits.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/game.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 组合数字电路 {#api-35a1a8083671c8cd21d2}

源码：`src/stdlib/game/circuits.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/circuits.el#L1)

把普通单比特门网表校验成可重复求值的计划。

## CircuitOperation {#api-82ad24a1ad74d47e72ab}

源码：`src/stdlib/game/circuits.el:15` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/circuits.el#L15)

指定门的逻辑操作。`Low` 和 `High` 不接输入，`Not` 接一个输入，二元逻辑门接两个输入。`Select` 按选择线、真分支、假分支的顺序接三条输入线。

```el-signature
export enum CircuitOperation
```

### 示例：选择异或操作

```el
import { CircuitGate, CircuitOperation } from "el:game/circuits.el"
let parityGate = CircuitGate("parity", CircuitOperation.Xor, @["a", "b"])
```

## CircuitGate {#api-8a0a465d4962cf4e8aac}

源码：`src/stdlib/game/circuits.el:24` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/circuits.el#L24)

声明一条输出线、逻辑操作和按操作要求排序的输入线。电路在构造网表时校验连线及输入数量。

```el-signature
export @assign(mode: "shared") class CircuitGate
```

### 示例：定义反相门

```el
import { CircuitGate, CircuitOperation } from "el:game/circuits.el"
let inverter = CircuitGate("inverted", CircuitOperation.Not, @["input"])
```

## CombinationalCircuitInstance {#api-155e927f67b2a53e1a0f}

源码：`src/stdlib/game/circuits.el:228` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/circuits.el#L228)

由已校验电路创建的独立组合线值。每次更新按声明顺序提交整个输入向量。

```el-signature
export @assign(mode: "shared") class CombinationalCircuitInstance
```

### 示例：更新实例的输入

```el
import { CircuitGate, CircuitOperation, CombinationalCircuit } from "el:game/circuits.el"
let definition = CombinationalCircuit(@["a", "b"], @[CircuitGate("both", CircuitOperation.And, @["a", "b"])], @["both"])
let instance = definition.instantiate(@[f, f])
instance.update(@[t, t])
let outputs = instance.outputs()
```

## CombinationalCircuit {#api-29e0452944cef243dc55}

源码：`src/stdlib/game/circuits.el:280` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/circuits.el#L280)

校验单驱动、无延迟组合网表。输入与输出的值按声明顺序排列。

```el-signature
export @assign(mode: "shared") class CombinationalCircuit
```

**参数**：inputs 外部驱动的线名。

**参数**：gates 门及其输入线名。门可引用后面声明的线。

**参数**：outputs 要读取的线名，按输出次序排列。

### 示例：计算与门输出

```el
import { CircuitGate, CircuitOperation, CombinationalCircuit } from "el:game/circuits.el"
let definition = CombinationalCircuit(@["a", "b"], @[CircuitGate("both", CircuitOperation.And, @["a", "b"])], @["both"])
let outputs = definition.evaluate(@[t, f])
```

## CircuitRegister {#api-b48486952d990ac17762}

源码：`src/stdlib/game/circuits.el:305` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/circuits.el#L305)

单比特寄存器。在指定时钟边沿读取数据线的旧阶段值。

```el-signature
export @assign(mode: "copy") class CircuitRegister
```

### 示例：在上升沿采样数据线

```el
import { CircuitRegister } from "el:game/circuits.el"
let register = CircuitRegister("stored", "data", "clock")
```

## ClockedCircuitInstance {#api-7681f724532e71d256bb}

源码：`src/stdlib/game/circuits.el:409` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/circuits.el#L409)

单所有者按顺序调用 step。对同一拍的所有数据线采样完成后才发布状态。

```el-signature
export @assign(mode: "shared") class ClockedCircuitInstance
```

### 示例：推进一个时钟边沿

```el
import { CircuitRegister, ClockedCircuit } from "el:game/circuits.el"
let definition = ClockedCircuit(@["clock", "data"], @[], @[CircuitRegister("stored", "data", "clock")], @["stored"])
let instance = definition.instantiate(@[f, f])
instance.step(@[t, t])
let outputs = instance.outputs()
```

## ClockedCircuit {#api-c542a927ee91ad7e4e2d}

源码：`src/stdlib/game/circuits.el:439` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/circuits.el#L439)

校验共享组合计划和有初值的单比特寄存器。数值按各自的声明次序排列。

```el-signature
export @assign(mode: "shared") class ClockedCircuit
```

### 示例：建立单寄存器网表

```el
import { CircuitRegister, ClockedCircuit } from "el:game/circuits.el"
let definition = ClockedCircuit(@["clock", "data"], @[], @[CircuitRegister("stored", "data", "clock")], @["stored"])
let instance = definition.instantiate(@[f, f])
```
