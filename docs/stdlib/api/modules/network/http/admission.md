# network/http/admission.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/network.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## HTTP 服务分层准入 {#api-9fbb2b78f3600319510e}

源码：`src/stdlib/network/http/admission.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/network/http/admission.el#L1)

同一容量可跨监听器共享。每个昂贵操作类别使用自己的容量，控制和清理不经业务队列。
