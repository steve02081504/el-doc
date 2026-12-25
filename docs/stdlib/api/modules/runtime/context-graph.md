# runtime/context-graph.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/runtime.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 执行上下文图准入遍历 {#api-6077293c3134770121d6}

源码：`src/stdlib/runtime/context-graph.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/runtime/context-graph.el#L1)

在稳定区域锁下只读遍历对象图，拒绝未登记裸指针、作用域独占分配与失效引用。
