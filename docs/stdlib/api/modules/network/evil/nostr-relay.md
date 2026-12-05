# network/evil/nostr-relay.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/network.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## evil 的 Nostr 中继传输 {#api-067f83b6b07915484f3a}

源码：`src/stdlib/network/evil/nostr-relay.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/evil/nostr-relay.el#L1)

单连接提供 NIP-01 帧和事件认证。调用方负责订阅路由、回执关联、重连和发布截止时间。
签名密钥由本地调用方管理，验签默认使用标准库 BIP-340 实现。
