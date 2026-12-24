# graphics/math-typesetting/parser.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/graphics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 数学记号解析 {#api-81689b4c9a9ec0b8f7b2}

源码：`src/stdlib/graphics/math-typesetting/parser.el:4` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/graphics/math-typesetting/parser.el#L4)

每个物理行独立恢复。词法和排版树只处理记号，不解析 EL 名字或计算数值。

## parseMath {#api-c077037e8ed50d55ff95}

源码：`src/stdlib/graphics/math-typesetting/parser.el:286` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/graphics/math-typesetting/parser.el#L286)

输入不含外层标记。每个有误的行报告首个错误，下一行继续独立解析。

```el-signature
export fn parseMath(source: Text): MathDocument
```

**返回类型**：[`MathDocument`](../../../types.md#api-8d00a36ef583af46ca5b)

### 示例：解析公式源码

```el
import { parseMath } from "el:graphics/math-typesetting/"
let doc = parseMath("a^2 + b^2 = c^2")
```
