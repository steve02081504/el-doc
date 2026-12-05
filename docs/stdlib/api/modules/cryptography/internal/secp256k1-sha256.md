# cryptography/internal/secp256k1-sha256.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/cryptography.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## secp256k1 私钥计算用定宽 SHA-256 {#api-b1f5f2048b59b86e9b98}

源码：`src/stdlib/cryptography/internal/secp256k1-sha256.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/internal/secp256k1-sha256.el#L1)

为签名实现提供增量 SHA-256，使用定宽字状态并支持显式清理。
