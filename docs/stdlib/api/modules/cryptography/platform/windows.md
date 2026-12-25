# cryptography/platform/windows.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/cryptography.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## Windows 平台流式 SHA-256 {#api-b88a5176b1dd3dd6d6f6}

源码：`src/stdlib/cryptography/platform/windows.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/platform/windows.el#L1)

使用 Windows CNG 流式哈希原语分片散列任意长度字节序列，错误一律抛出 `CryptoError`。
