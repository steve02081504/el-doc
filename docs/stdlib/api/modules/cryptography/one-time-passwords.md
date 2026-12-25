# cryptography/one-time-passwords.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/cryptography.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 一次性密码 {#api-15e04febf6216cb94afe}

源码：`src/stdlib/cryptography/one-time-passwords.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/one-time-passwords.el#L1)

提供全进制通用的泛型 `Otp<hashType = DefaultHash>` 以及便捷 HOTP/TOTP 接口。
在二进制 8-bit 目标上默认便捷函数遵循 RFC 4226/6238（HMAC-SHA1）；在非二进制目标上自动使用基数原生 `DefaultHash`。

## Otp {#api-bdfde42d7077f8c82627}

源码：`src/stdlib/cryptography/one-time-passwords.el:38` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/one-time-passwords.el#L38)

泛型基数原生 HOTP / TOTP 工厂，默认绑定 `DefaultHash`；传入 `Sha1` 时在二进制目标上严格符合 RFC 4226 / RFC 6238。

```el-signature
export @pure fn Otp<hashType: type = DefaultHash>: type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

### 示例：使用默认哈希生成一次性密码密钥

```el
import { Otp } from "el:cryptography/one-time-passwords.el"
let DefaultOtp = Otp<>
let secret = DefaultOtp.newSecret()
secret.close()
```
