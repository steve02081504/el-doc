# text/patterns/prefix-domain.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/text.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 文本前缀域 {#api-14ec14b581d94e1eb8e9}

源码：`src/stdlib/text/patterns/prefix-domain.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/patterns/prefix-domain.el#L1)

对 Unicode 前缀建立可组合的不可变文本域。

## textPrefix {#api-c7d3735f6503085affdf}

源码：`src/stdlib/text/patterns/prefix-domain.el:185` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/patterns/prefix-domain.el#L185)

返回接受该 Unicode 前缀及其所有扩展的不可变域。

```el-signature
export fn textPrefix(prefix: Text): TextPrefixDomain
```

**返回类型**：[`TextPrefixDomain`](../../../types.md#api-6171e27e40da95440b03)

**参数**：prefix 路径按 Unicode 标量比较，区分大小写。

### 示例：检查文本是否在指定前缀域中

```el
import { textPrefix } from "el:text/patterns/"
let assets = textPrefix("assets/")
console.stdout.writeLine(assets.contains("assets/icon.png"))
```

## textKey {#api-a107e89b7f86f58dba4c}

源码：`src/stdlib/text/patterns/prefix-domain.el:196` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/patterns/prefix-domain.el#L196)

返回仅接受指定 Unicode 标量序列的不可变域。

```el-signature
export fn textKey(key: Text): TextPrefixDomain
```

**返回类型**：[`TextPrefixDomain`](../../../types.md#api-6171e27e40da95440b03)

### 示例：匹配完整键，不接受更长的键

```el
import { textKey } from "el:text/patterns/prefix-domain.el"
let target = textKey("theme")
console.stdout.writeLine(target.contains("theme"))
console.stdout.writeLine(target.contains("theme.dark"))
```
