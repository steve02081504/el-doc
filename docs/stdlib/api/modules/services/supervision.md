# services/supervision.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/services.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 独占任务驱动的长期状态所有者 {#api-1f8a0259eaea3ff26846}

源码：`src/stdlib/services/supervision.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/services/supervision.el#L1)

一个监督器只交给一个任务。不得在处理器内等待其他所有者，后续请求由外层收到结果后发起。
消息编码必须稳定、可逆。处理器只从快照计算新状态与回复，外部副作用另用幂等协议。
