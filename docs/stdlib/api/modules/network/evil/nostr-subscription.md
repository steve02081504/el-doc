# network/evil/nostr-subscription.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/network.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## evil 的常驻 Nostr 订阅 {#api-69af643f6d426dea537b}

源码：`src/stdlib/network/evil/nostr-subscription.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/evil/nostr-subscription.el#L1)

一次持有一个原生订阅连接。掉线时轮转配置的中继，向调用方交付匹配且已验签的事件。
