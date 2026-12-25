# text/char-code-domain.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/text.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 字符码域 {#api-2388bd6d26d8b3ceddcf}

源码：`src/stdlib/text/char-code-domain.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/char-code-domain.el#L1)

从文本中提取可组合的离散字符值域。

## charCodes {#api-9c6be49dfdc7902f40c7}

源码：`src/stdlib/text/char-code-domain.el:84` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/char-code-domain.el#L84)

返回接受文本中已出现的字符值的不可变域。字符的存储位宽不影响成员资格。

```el-signature
@valueDomain(subject: "scalar_code_set")
export fn charCodes(text: Text): CharCodeDomain
```

**返回类型**：[`CharCodeDomain`](../../types.md#api-885c827bd8088d6ff617)

### 示例：忽略出现顺序和重复次数比较字符集合

```el
import { charCodes } from "el:text/char-code-domain.el"
let first = charCodes("海岸海")
console.stdout.writeLine(first.equivalent(charCodes("岸海")))
```
