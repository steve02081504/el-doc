# text/parsing/tokens.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/text.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 输入记号解析 {#api-255f37d226dbff147ed4}

源码：`src/stdlib/text/parsing/tokens.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/parsing/tokens.el#L1)

提供以 ASCII 空白分隔的输入记号解析器。

## decimal {#api-1e452bec3254d5cfc5e9}

源码：`src/stdlib/text/parsing/tokens.el:51` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/parsing/tokens.el#L51)

构造解析十进制数字记号的解析器；前导 ASCII 空白会被跳过。

```el-signature
export fn decimal(target: type = Number)
```

**参数**：target 目标数值类型，默认为 `Number`；可传入带 `where { ... }` 约束的精化类型。

**返回值**：解析数字记号的解析器。

### 示例：解析十进制记号

```el
import { decimal } from "el:text/parsing/tokens.el"
let value = decimal(Number).parse(" 1.5")
```
