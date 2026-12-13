# services/shard.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/services.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 单个 Raft 复制组内的服务分片。每个分片独占一张无二级索引的原始表。 {#api-2fe1a4cf86175a244e3e}

源码：`src/stdlib/services/shard.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/services/shard.el#L1)

管理端负责部署和接管，业务端只使用取得的世代。所有变换必须确定、无外部副作用且不得重入事务。
