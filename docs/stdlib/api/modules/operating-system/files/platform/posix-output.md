# operating-system/files/platform/posix-output.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/operating-system.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## POSIX 原生输出适配 {#api-ec5916bbf230b95878ee}

源码：`src/stdlib/operating-system/files/platform/posix-output.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/files/platform/posix-output.el#L1)

通过 libc FILE* 与线程定向 SIGPIPE 守卫实现原生输出打开、短写、刷新与关闭。
