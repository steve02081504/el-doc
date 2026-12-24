# culture/index.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/culture.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 地区代码与语言标签 {#api-b61b0226dcd6072bf4a4}

源码：`src/stdlib/culture/index.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/culture/index.el#L1)



## regionCode {#api-352f37986f69275a8bef}

源码：`src/stdlib/culture/index.el:29` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/culture/index.el#L29)

校验两字母地区代码并返回小写形式。无效代码或完整语言标签会触发 `RangeError`。

```el-signature
export fn regionCode(code: Text): Text
```

**返回类型**：[`Text`](../text/text.md#api-6116e54b075df026a90a)

### 示例：用法

```el
import { regionCode } from "el:culture/"
console.stdout.writeLine(regionCode("CN"))
```

## localeRegion {#api-a3bcee449997ddd8738a}

源码：`src/stdlib/culture/index.el:41` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/culture/index.el#L41)

提取语言标签中明示的有效两字母地区，返回小写代码。没有有效地区时返回 `nil`，不根据语言或书写系统推测地区。

```el-signature
export fn localeRegion(locale: Text): Text | nil_t
```

**返回类型**：[`Text`](../text/text.md#api-6116e54b075df026a90a) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

### 示例：用法

```el
import { localeRegion } from "el:culture/"
console.stdout.writeLine(localeRegion("zh-Hant-TW"))
```

## currentLocaleRegion {#api-571b269e9e2d5d72c19e}

源码：`src/stdlib/culture/index.el:55` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/culture/index.el#L55)

从当前配置的语言标签中提取明示地区。标签没有有效地区时返回 `nil`。

```el-signature
export fn currentLocaleRegion(): Text | nil_t
```

**返回类型**：[`Text`](../text/text.md#api-6116e54b075df026a90a) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

### 示例：用法

```el
import { currentLocaleRegion } from "el:culture/"
console.stdout.writeLine(currentLocaleRegion() ? "未指定地区")
```
