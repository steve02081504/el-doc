# game/circuit-buses.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/game.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 多位数字电路 {#api-edeb3b3ef739b9886b0a}

源码：`src/stdlib/game/circuit-buses.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/circuit-buses.el#L1)

校验总线接线后，交由位级计划执行组合门及同步寄存器。

## CircuitBus {#api-a45d1ec52d36f1691546}

源码：`src/stdlib/game/circuit-buses.el:15` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/circuit-buses.el#L15)

为网表声明一条具名总线。总线宽度必须是正整数，名称必须非空。

```el-signature
export @assign(mode: "copy") class CircuitBus
```

### 示例：声明两位数据总线

```el
import { CircuitBus } from "el:game/circuit-buses.el"
let dataBus = CircuitBus("data", 2)
```

## ClockedBusCircuit {#api-cffd5138cae62313fccc}

源码：`src/stdlib/game/circuit-buses.el:109` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/circuit-buses.el#L109)

将多位总线网表展开成可实例化的位级电路。门逐位计算。`Select` 的选择器和寄存器时钟各占一位，参与运算或采样的数据总线必须等宽。

```el-signature
export @assign(mode: "shared") class ClockedBusCircuit
```

### 示例：对两位输入逐位反相

```el
import { CircuitBus, ClockedBusCircuit } from "el:game/circuit-buses.el"
import { CircuitGate, CircuitOperation } from "el:game/circuits.el"
let plan = ClockedBusCircuit(@[CircuitBus("data", 2), CircuitBus("inverted", 2)], @["data"], @[CircuitGate("inverted", CircuitOperation.Not, @["data"])], @[], @["inverted"])
let circuit = plan.instantiate(@[@[t, f]])
let inverted = circuit.outputs()[0]
```
