# memory/native/words.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/memory.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 原生指数宽度字 {#api-d5077926c8fc4a204825}

源码：`src/stdlib/memory/native/words.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/native/words.el#L1)

按目标基数 `dit_radix()` 的指数 `E` 暴露原生无符号/有符号字类型（宽度恒为 `dit_radix() ^ E` 个 dit）。
例如二进制下 `E = 3, 4, 5, 6` 对应 8/16/32/64 位；三进制下对应 27/81/243/729 位。

## Word {#api-b4df158baf8b36f8e967}

源码：`src/stdlib/memory/native/words.el:20` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/native/words.el#L20)

返回目标基数下宽度为 `dit_radix() ^ exponent` 个 dit 的原生无符号字类型。

```el-signature
export @pure fn Word<exponent: Number>: type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

### 示例：获取指数宽度无符号字类型

```el
import { Word } from "el:memory/native/words.el"
let ByteWord: type = Word(3)
let value: ByteWord = ByteWord(7)
```

## SignedWord {#api-b7bca3bcaad819748c0e}

源码：`src/stdlib/memory/native/words.el:35` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/native/words.el#L35)

返回目标基数下宽度为 `dit_radix() ^ exponent` 个 dit 的原生有符号字类型。

```el-signature
export @pure fn SignedWord(exponent: Number): type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

### 示例：获取指数宽度有符号字类型

```el
import { SignedWord } from "el:memory/native/words.el"
let SmallSigned: type = SignedWord(3)
let value: SmallSigned = SmallSigned(-3)
```

## wordDitWidth {#api-98f8cb1b84ad9fa19584}

源码：`src/stdlib/memory/native/words.el:50` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/memory/native/words.el#L50)

返回给定指数在当前目标基数下的总 dit 宽度：`dit_radix() ^ exponent`。

```el-signature
export @pure fn wordDitWidth(exponent: Number): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：计算指数对应的 dit 宽度

```el
import { wordDitWidth } from "el:memory/native/words.el"
let width = wordDitWidth(3)
console.stdout.writeLine(width)
```
