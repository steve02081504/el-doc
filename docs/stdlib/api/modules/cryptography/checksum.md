# cryptography/checksum.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/cryptography.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 基数原生校验和 {#api-f1db8e64b64c3eea01ef}

源码：`src/stdlib/cryptography/checksum.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/checksum.el#L1)

`Checksum<exponent: E>` 使用原生字 `Word<E>` 与 EIR `dit.add.mod` 提供基数原生快速完整性校验：
二进制默认 `exponent = 5` 为 32-bit 校验和，三进制为 243-trit 校验和。

## Checksum {#api-d96a3cca563914374b9f}

源码：`src/stdlib/cryptography/checksum.el:47` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/cryptography/checksum.el#L47)

默认 `exponent = 5`（二进制 32-bit，三进制 243-trit）。

```el-signature
export @assign(mode: "shared") class Checksum
```

### 示例：计算缓冲区的流式校验和

```el
import { Checksum } from "el:cryptography/checksum.el"
import { Buffer } from "el:streams/buffer.el"
let sum = Checksum()
sum.update(Buffer.from(@[1, 2, 3, 4]))
let value = sum.finishNumber()
```
