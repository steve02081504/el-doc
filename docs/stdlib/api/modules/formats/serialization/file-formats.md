# formats/serialization/file-formats.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/formats.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 序列化文件格式 {#api-2e1d6eb62581c31a29b3}

源码：`src/stdlib/formats/serialization/file-formats.el:2` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/serialization/file-formats.el#L2)

提供 EOL 与 EOD 文件格式适配器。

## EodFormat {#api-b8d623f45ed4a2fff6dc}

源码：`src/stdlib/formats/serialization/file-formats.el:68` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/serialization/file-formats.el#L68)

构造 EOD 数位文件读写器。可显式指定不超过目标基数的 radix。

```el-signature
export @assign(mode: "copy") class EodFormat
```

### 示例：按基数二写读文本值

```el
import { EodFormat } from "el:formats/"
let codec = EodFormat(radix: 2)
let value = codec.decode(codec.encode("EL"))
```
