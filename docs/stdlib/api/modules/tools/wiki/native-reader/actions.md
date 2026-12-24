# tools/wiki/native-reader/actions.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/tools.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## 原生 Wiki 阅读器延迟副作用执行器 {#api-778846601d2200c94ef9}

源码：`src/stdlib/tools/wiki/native-reader/actions.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/native-reader/actions.el#L1)

在窗口事件泵返回后统一执行阅读进度持久化、任务切换、附件另存对话框与外部链接打开，避免阻塞同步输入回调。
