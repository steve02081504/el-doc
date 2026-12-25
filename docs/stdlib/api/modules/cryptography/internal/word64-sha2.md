# cryptography/internal/word64-sha2.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/cryptography.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 定宽 64 位字 SHA-2 摘要内核 {#api-c4fe22355fe5309739fb}

源码：`src/stdlib/cryptography/internal/word64-sha2.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/internal/word64-sha2.el#L1)

提供参数化的定宽 `Word64` SHA-256、SHA-384 与 SHA-512 增量摘要实现。
既供私钥签名路径（secp256k1 / Ed25519）直接以定宽字运转并即时清零状态，
也供 `wire/sha2.el` 在 64 位二进制目标上作为高性能底层内核。
