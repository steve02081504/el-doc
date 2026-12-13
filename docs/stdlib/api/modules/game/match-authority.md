# game/match-authority.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/game.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 对局权威交接 {#api-d6238db7eebf5f218d06}

源码：`src/stdlib/game/match-authority.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/game/match-authority.el#L1)

每局由一个存活的可信协调端持有 GameMatch。认证会话只绑定自己的 GameAuthority，
不下发协调端或其他主机的令牌。只有协调端提交的状态可向玩家发布。
