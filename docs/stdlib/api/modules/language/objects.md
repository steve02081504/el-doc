# language/objects.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/language.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 对象字段操作 {#api-4e15335b9f2ff6675736}

源码：`src/stdlib/language/objects.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/objects.el#L1)

提供自身字段枚举、读写、赋值及动态对象快照。

## ownKeyCount {#api-7f663edadbdc0b343c1b}

源码：`src/stdlib/language/objects.el:21` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/objects.el#L21)

返回自身字段数量，不先创建键数组，供有界枚举预留工作空间。

```el-signature
export fn ownKeyCount(value): Natural
```

**返回类型**：[`Natural`](../number/integer-types.md#api-463502a3ebd53d95a880)

### 示例：查询对象字段数

```el
import { ownKeyCount } from "el:language/objects.el"
console.stdout.writeLine(ownKeyCount(@{ name: "EL", version: "1" }))
```

## ownKeys {#api-12024a4a58f585d748ad}

源码：`src/stdlib/language/objects.el:30` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/objects.el#L30)

返回对象自身字段名的数组。

```el-signature
export fn ownKeys(value): DynamicArray<element: Text>
```

**返回类型**：[`DynamicArray`](../collections/arrays/dynamic.md#api-1d30e7929db536315a31)<element: [`Text`](../text/text.md#api-6116e54b075df026a90a)>

### 示例：枚举配置对象的字段

```el
import { ownKeys } from "el:language/objects.el"
const keys = ownKeys(@{ name: "EL", version: "1" })
```

## readField {#api-66d9ccc870e53273b8e2}

源码：`src/stdlib/language/objects.el:56` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/objects.el#L56)

按运行时文本键读取对象字段。动态对象中缺失的字段返回 nil。

```el-signature
export fn readField(value, key: Text)
```

### 示例：按文本键读动态对象

```el
import { readField } from "el:language/objects.el"
const name = readField(@{ name: "EL" }, "name")
```

## DynamicObject {#api-e3d29af11f62e4970b53}

源码：`src/stdlib/language/objects.el:93` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/objects.el#L93)

可在运行时添加动态字段的开放存储对象。

```el-signature
@assign(mode: "shared") @dynamic
export class DynamicObject
```

### 示例：创建对象

```el
let object = DynamicObject()
```
