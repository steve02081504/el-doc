# platform/windows/winsock-api.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/platform.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## Windows Winsock ABI {#api-c55bac462591ed263231}

源码：`src/stdlib/platform/windows/winsock-api.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/platform/windows/winsock-api.el#L1)

统一封装 `ws2_32.dll` 外部符号、共享常量与线程安全的 `WSAStartup` 生命周期。
