# runtime/execution-context.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/runtime.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 执行上下文核心操作 {#api-53eda9fb85b45ecf425c}

源码：`src/stdlib/runtime/execution-context.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/runtime/execution-context.el#L1)

提供线程逻辑/物理上下文定位、记录分配、附着与条目查找及关闭判定；全程使用指针比较，不依赖 ptrtoint。
