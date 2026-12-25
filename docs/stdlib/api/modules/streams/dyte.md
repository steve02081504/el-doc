# streams/dyte.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/streams.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 目标地址单元值 {#api-0ade4d78eb622c69cced}

源码：`src/stdlib/streams/dyte.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/streams/dyte.el#L1)

提供基数原生、无装箱的单个可寻址存储单元 `Dyte`。

## Dyte {#api-9d2cbd348a36724452d6}

源码：`src/stdlib/streams/dyte.el:21` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/streams/dyte.el#L21)

表示当前目标上一个可寻址存储单元（无装箱、值复制），支持逐 dit 访问与 EIR 逐位模运算。
二进制机器上对应 8-bit 字节；三进制机器上对应完整的目标寻址单元（如 27-trit）。

```el-signature
export @assign(mode: "copy") class Dyte
```

### 示例：构造并读取单个地址单元的指定 dit

```el
import { Dyte } from "el:streams/"

let unit = Dyte(5)
let lowDit = unit[0]
```
