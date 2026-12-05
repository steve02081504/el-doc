# database/admin/durable-writes.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/database.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 服务写入结果、成功审计与出站事件 {#api-bb9b3cccfc69069c64ba}

源码：`src/stdlib/database/admin/durable-writes.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/admin/durable-writes.el#L1)

按请求令牌记录写入事务、提交结果和终止状态，供服务查询及重放时判定。
