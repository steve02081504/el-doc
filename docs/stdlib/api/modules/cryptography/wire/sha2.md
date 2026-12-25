# cryptography/wire/sha2.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/cryptography.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## SHA-2 摘要族 {#api-e01eed47bad54cff6571}

源码：`src/stdlib/cryptography/wire/sha2.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/wire/sha2.el#L1)

提供按变体参数化的 SHA-256、SHA-384 与 SHA-512 流式及一次性摘要实现。
在 64 位二进制目标上自动委托定宽 `Word64Sha2` 内核，非 64 位二进制目标回退便携精确整数路径。
