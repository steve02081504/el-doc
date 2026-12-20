# text/patterns/lexical.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/text.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 词法模式 {#api-e507a9f42c56088740be}

源码：`src/stdlib/text/patterns/lexical.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/patterns/lexical.el#L1)

提供数字、标识符与文本的词法匹配模式。

## decimal {#api-1716fb43e020e0d2c224}

源码：`src/stdlib/text/patterns/lexical.el:62` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/patterns/lexical.el#L62)

匹配十进制数并按目标类型转换。整数部分必填，小数点后和指数标记后都至少需要一位数字。

```el-signature
export fn decimal(target: type = Number, format: DecimalFormat = DecimalFormat.General): Pattern<output: target>
```

**返回类型**：[`Pattern`](../../../types.md#api-bd89f1e74ac0a63ed21c)<output: [`target`](../../../types.md#api-4625012c9cc53f7bee0b)>

**参数**：target 默认得到 Number。传入 Natural 可要求非负整数。

**参数**：format 通用模式允许前导正号。JSON 模式限制符号和整数部分的前导零，校验整段输入时使用 parse。

### 示例：解析科学计数法和非负数量

```el
import { decimal } from "el:text/patterns/index.el"
let distance = decimal().asParser().parse("1.25e2")
let count = decimal(Natural).asParser().parse("72")
```
