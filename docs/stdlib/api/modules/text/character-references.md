# text/character-references.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/text.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 命名字符引用查询 {#api-f9c2de186db0bc6b8555}

源码：`src/stdlib/text/character-references.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/character-references.el#L1)

按名称的 ASCII 字典序存储 HTML5 命名字符引用的平行名称表与解码文本表，支持零步长算术的二分查找。

## lookupNamedCharacterReference {#api-f5bc6fa26028f019881f}

源码：`src/stdlib/text/character-references.el:21` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/character-references.el#L21)

按区分大小写的 HTML5 实体名（不含 `&` 与 `;`）查找对应的解码文本；未命中时返回 `nil`。

```el-signature
export fn lookupNamedCharacterReference(name: Text): Text | nil_t
```

**返回类型**：[`Text`](text.md#api-6116e54b075df026a90a) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

### 示例：查找命名字符引用

```el
import { lookupNamedCharacterReference } from "el:text/character-references.el"

let symbol = lookupNamedCharacterReference("copy")
```
