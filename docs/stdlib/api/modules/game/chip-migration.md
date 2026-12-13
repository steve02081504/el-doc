# game/chip-migration.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/game.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 跨世界 RAM 所有权交接 {#api-ab5a97110ed68ab74b55}

源码：`src/stdlib/game/chip-migration.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/chip-migration.el#L1)

交易标识、两端身份和控制消息的真实性由宿主权威会话保障。
同一交易使用独占的目标存档目录，撤销后不再复用交易标识。
