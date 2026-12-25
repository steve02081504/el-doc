# text/patterns/prefix-domain.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/text.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [TextPrefixDomain.longestPrefix](#api-c70b182080c34c0c1fa5)

## 文本前缀域 {#api-14ec14b581d94e1eb8e9}

源码：`src/stdlib/text/patterns/prefix-domain.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/patterns/prefix-domain.el#L1)

对 Unicode 前缀建立可组合的不可变文本域。

## TextPrefixDomain.longestPrefix {#api-c70b182080c34c0c1fa5}

源码：`src/stdlib/text/patterns/prefix-domain.el:167` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/patterns/prefix-domain.el#L167)

从指定 Unicode 标量位置开始，返回域接受的最长前缀。未匹配返回 nil，空匹配返回空文本。

```el-signature
fn longestPrefix(value: Text, start: Natural = 0): Text | nil_t
```

**返回类型**：[`Text`](../text.md#api-6116e54b075df026a90a) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：取最长键

```el
import { textKeys } from "el:text/patterns/prefix-domain.el"
let key = textKeys(@["a", "ab"]).longestPrefix("abc")
```

## textPrefix {#api-c7d3735f6503085affdf}

源码：`src/stdlib/text/patterns/prefix-domain.el:224` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/patterns/prefix-domain.el#L224)

返回接受该 Unicode 前缀及其所有扩展的不可变域。

```el-signature
@valueDomain(subject: "prefix_set")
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

源码：`src/stdlib/text/patterns/prefix-domain.el:235` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/patterns/prefix-domain.el#L235)

返回仅接受指定 Unicode 标量序列的不可变域。

```el-signature
@valueDomain(subject: "exact_key_set")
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

## textKeys {#api-85b06046cd9db3dd521a}

源码：`src/stdlib/text/patterns/prefix-domain.el:251` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/patterns/prefix-domain.el#L251)

返回仅接受所列完整文本的不可变域。分半合并以避免逐项重建整棵前缀树。

```el-signature
export fn textKeys(keys: Text[]): TextPrefixDomain
```

**返回类型**：[`TextPrefixDomain`](../../../types.md#api-6171e27e40da95440b03)

### 示例：构建多个完整键的集合

```el
import { textKeys } from "el:text/patterns/prefix-domain.el"
let keys = textKeys(@["red", "green"])
```
