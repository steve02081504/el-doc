# cryptography/platform/windows-cng.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/cryptography.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## Windows CNG 公共原语 {#api-a1bb3520e6950d327a1b}

源码：`src/stdlib/cryptography/platform/windows-cng.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/platform/windows-cng.el#L1)

统一封装 `bcrypt.dll` 外部符号、NTSTATUS 判定、安全缓冲区、八位组读写与受互斥锁保护的 CNG 密钥句柄。
