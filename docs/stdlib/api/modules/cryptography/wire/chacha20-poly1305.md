# cryptography/wire/chacha20-poly1305.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/cryptography.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## ChaCha20-Poly1305 {#api-e7d6765fdcfed2501ab3}

源码：`src/stdlib/cryptography/wire/chacha20-poly1305.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/wire/chacha20-poly1305.el#L1)

提供认证加密与先验证后解密的 ChaCha20-Poly1305 接口（RFC 8439 第 2.8 节）。

## ChaCha20Poly1305 {#api-1649f6c0aac44b0db8bf}

源码：`src/stdlib/cryptography/wire/chacha20-poly1305.el:63` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/wire/chacha20-poly1305.el#L63)

提供符合 RFC 8439 的 ChaCha20-Poly1305 认证加密与验证解密。

```el-signature
export @assign(mode: "shared") class ChaCha20Poly1305
```

### 示例：加密并验证解密短消息

```el
import { ChaCha20Poly1305 } from "el:cryptography/wire/chacha20-poly1305.el"
import { randomUnits } from "el:cryptography/mac.el"
import { Buffer } from "el:streams/buffer.el"
let key = randomUnits(32)
let nonce = randomUnits(12)
let sealed = ChaCha20Poly1305.seal(key, nonce, Buffer.from(@[72, 105]))
let plaintext = ChaCha20Poly1305.open(key, nonce, sealed)
```
