# services/rolling.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/services.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 同一服务的一轮滚动发布。控制端逐步调用 step，流量端可以并发 dispatch。 {#api-e1935704307bcadcbd9d}

源码：`src/stdlib/services/rolling.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/services/rolling.el#L1)

每次只多开一个实例。回退时以原版本逆序补位，先重新验证持久状态可读写，再切流。
