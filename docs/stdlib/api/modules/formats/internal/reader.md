# formats/internal/reader.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/formats.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 格式解析读取器 {#api-a2a2428cc9df5dd0fe4d}

源码：`src/stdlib/formats/internal/reader.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/internal/reader.el#L1)



## FormatReader {#api-6294acf3e2019c5687f5}

源码：`src/stdlib/formats/internal/reader.el:20` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/internal/reader.el#L20)

供格式解析器使用的内部标量读取器。跟踪当前位置与资源预算，允许不推进位置地查看输入。

```el-signature
@assign(mode: "shared")
export class FormatReader
```

### 示例：查看文本开头的标量值

```el
import { FormatReader } from "el:formats/internal/reader.el"
let reader = FormatReader("A")
console.stdout.writeLine(reader.code())
```
