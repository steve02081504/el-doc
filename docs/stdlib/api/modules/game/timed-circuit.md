# game/timed-circuit.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/game.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 四态时序电路 {#api-261a18515fd7ae381a67}

源码：`src/stdlib/game/timed-circuit.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/timed-circuit.el#L1)

同一 tick 先合并外部输入和到期驱动，再稳定组合网络，最后采样传输延迟。
