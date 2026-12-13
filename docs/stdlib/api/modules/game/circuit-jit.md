# game/circuit-jit.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/game.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 组合电路本机特化 {#api-bc3f4b7de5dd957d2106}

源码：`src/stdlib/game/circuit-jit.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/circuit-jit.el#L1)

仿真所有者可在事件间调用 circuit.executionPlan.specialize(compileCircuit)。
编译时只读取已校验的位级计划，外部线名不进入代码或符号表。
