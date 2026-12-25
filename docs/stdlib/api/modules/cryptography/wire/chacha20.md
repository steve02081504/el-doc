# cryptography/wire/chacha20.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/cryptography.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## ChaCha20 {#api-6fc69bb0466737c22f33}

源码：`src/stdlib/cryptography/wire/chacha20.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/wire/chacha20.el#L1)

提供 RFC 8439 ChaCha20 密钥流与字节异或操作。

## chacha20Xor {#api-bc6e38fd8c8bdc416eae}

源码：`src/stdlib/cryptography/wire/chacha20.el:111` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/wire/chacha20.el#L111)

将 ChaCha20 密钥流与输入字节异或，得到同长度输出。

```el-signature
export fn chacha20Xor(key: Buffer | BufferSlice, nonce: Buffer | BufferSlice, initialCounter: Number, input: Buffer | BufferSlice): Buffer
```

**返回类型**：[`Buffer`](../../streams/buffer.md#api-80af2b4a017fc9c8d506)

**参数**：key 恰好 32 字节的密钥。

**参数**：nonce 恰好 12 字节的 nonce；同一密钥下不得重用。

**参数**：initialCounter 首个 32 位块计数器。

**参数**：input 要处理的缓冲区。

**返回值**：与输入等长的异或结果缓冲区。

**失败与异常**：密钥、nonce、计数器或输入无效，或块计数器将溢出时抛出 CryptoError。

**注意**：此低层流密码操作不提供认证；同一密钥下 nonce 必须唯一。

### 示例：处理一段字节

```el
import { chacha20Xor } from "el:cryptography/wire/chacha20.el"
import { randomUnits } from "el:cryptography/mac.el"
import { Buffer } from "el:streams/buffer.el"
let key = randomUnits(32)
let nonce = randomUnits(12)
let output = chacha20Xor(key, nonce, 1, Buffer.from(@[72, 105]))
```
