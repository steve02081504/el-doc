# streams/word-buffer.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/streams.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 原生字缓冲区 {#api-6548942d18249f8080ea}

源码：`src/stdlib/streams/word-buffer.el:14` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/streams/word-buffer.el#L14)

紧凑无装箱的 `Word<exponent>` 连续数组：
二进制下 `WordBuffer<exponent: 5>` 存 32-bit 原生字，三进制下存 243-trit 原生字。

## WordBuffer {#api-7a5ac2e4761a84e7f9da}

源码：`src/stdlib/streams/word-buffer.el:35` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/streams/word-buffer.el#L35)

返回以单块连续 `StorageRegion` 存储 `Word<exponent>` 的紧凑数组类。

```el-signature
export @pure fn WordBuffer<exponent: Number>: type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

### 示例：构造并读写原生字缓冲区

```el
import { Word } from "el:memory/native/words.el"
import { WordBuffer } from "el:streams/word-buffer.el"

let Words = WordBuffer<5>
let buffer = Words()
buffer.push(Word<exponent: 5>(7))
let first = buffer[0]
buffer.close()
```
