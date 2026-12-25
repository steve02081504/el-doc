# cryptography/pbkdf2.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/cryptography.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 泛型 PBKDF2 {#api-47dd3213b5fe3ac00853}

源码：`src/stdlib/cryptography/pbkdf2.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/pbkdf2.el#L1)

提供全进制通用的泛型 `Pbkdf2<hashType = DefaultHash>`；传入 `Sha1`/`Sha256` 时在二进制目标上严格符合 RFC 2898。

## Pbkdf2 {#api-9c92d51f476be6d900dc}

源码：`src/stdlib/cryptography/pbkdf2.el:21` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/pbkdf2.el#L21)

泛型基数原生 PBKDF2，默认绑定 `DefaultHash`。

```el-signature
export @pure fn Pbkdf2<hashType: type = DefaultHash>: type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

### 示例：使用默认基数原生哈希派生密钥

```el
import { Pbkdf2 } from "el:cryptography/pbkdf2.el"
import { Buffer } from "el:streams/buffer.el"
let Kdf = Pbkdf2<>
let derived = Kdf.derive(Buffer.from(@[112, 97, 115, 115]), Buffer.from(@[1, 2, 3, 4]), 1000, 32)
```
