# formats/limits.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/formats.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 格式资源限制 {#api-131cfa257dfac02a014a}

源码：`src/stdlib/formats/limits.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/limits.el#L1)

定义格式无关的输入/输出字节数与解析资源预算。

## FormatLimits {#api-58d6273bcca94c6e5df8}

源码：`src/stdlib/formats/limits.el:15` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/limits.el#L15)

配置格式读写的最大字节数与解析资源预算。

```el-signature
export class FormatLimits
```

### 示例：设置输入字节上限

```el
import { FormatLimits } from "el:formats/"
let limits = FormatLimits(@{ bytes: 8md })
```
