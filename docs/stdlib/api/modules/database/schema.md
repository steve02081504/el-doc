# database/schema.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/database.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 数据库模式 {#api-53648b6c5d4f6ddcc7bd}

源码：`src/stdlib/database/schema.el:8` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/schema.el#L8)

定义原生类型、列、关系模式和带缺失状态的行。

## numberType {#api-168a9f3fe6cac00dba75}

源码：`src/stdlib/database/schema.el:181` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/schema.el#L181)

返回表示 EL Number 的数据库类型描述。

```el-signature
export fn numberType(): ColumnType
```

**返回类型**：[`ColumnType`](../../types.md#api-d199337484221be4bbbc)

### 示例：获取数值类型描述

```el
let type = numberType()
```

## textType {#api-01c8b394aea64a8226e6}

源码：`src/stdlib/database/schema.el:189` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/schema.el#L189)

返回表示 EL Text 的数据库类型描述。

```el-signature
export fn textType(): ColumnType
```

**返回类型**：[`ColumnType`](../../types.md#api-d199337484221be4bbbc)

### 示例：获取文本类型描述

```el
let type = textType()
```

## RelationSchema {#api-57d01fae14e24a88809b}

源码：`src/stdlib/database/schema.el:296` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/schema.el#L296)

给关系命名并按顺序保存列声明；同一个关系内不允许重名列。

```el-signature
export @assign(mode: "copy")
class RelationSchema
```

### 示例：为一张读数表声明一列

```el
import { RelationSchema, defineColumn } from "el:database/schema.el"
let schema = RelationSchema("readings", @[defineColumn("value", Number)])
console.stdout.writeLine(schema.count)
```

## Row {#api-d2ec9e367b039d960c62}

源码：`src/stdlib/database/schema.el:439` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/schema.el#L439)

保存符合关系模式的行值及每个字段是否存在的信息。

```el-signature
export @assign(mode: "copy")
class Row
```

**参数**：schema 行对应的关系模式。

**参数**：values 按模式列顺序排列的值。

**参数**：present 可选的存在标记；缺失位置必须对应 nil 值。

**失败与异常**：值数量、存在标记数量或值类型与模式不符时抛出错误。

### 示例：由模式和两个值创建行

```el
// @external schema: RelationSchema
let row = Row(schema, @[1, "Ada"])
```

## defineColumn {#api-2830a663698fd3996750}

源码：`src/stdlib/database/schema.el:534` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/schema.el#L534)

以原生 EL 类型或数据库类型描述构造列声明；需要时可声明该列作为键。

```el-signature
export fn defineColumn(name: Text, nativeType: type, key: Bool = f, typeName: Text = "", keyCapability: KeyCapability | nil_t = nil, numeric: Bool = f, isBool: Bool = f): RelationColumn
```

**返回类型**：[`RelationColumn`](../../types.md#api-ffee513fd18987b03718)

### 示例：声明数值类型的读数列

```el
import { defineColumn } from "el:database/schema.el"
let column = defineColumn("value", Number)
console.stdout.writeLine(column.name)
```
