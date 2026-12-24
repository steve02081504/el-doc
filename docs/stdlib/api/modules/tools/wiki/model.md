# tools/wiki/model.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/tools.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## Wiki 核心内容模型与完整性校验 {#api-8fc912e4e6805391c0ff}

源码：`src/stdlib/tools/wiki/model.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/model.el#L1)

定义作者页面、模块文档、导出声明、关系边、课程、附件资源及 Wiki 快照模型，
并在构建与反序列化时校验身份唯一性、来源完整性和基数原生摘要。

## parseWikiDeclarationKind {#api-1fec3ec07b51977d6261}

源码：`src/stdlib/tools/wiki/model.el:37` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/model.el#L37)

将 Wiki 声明快照中保存的声明种类文本解析为强类型枚举；未知种类返回 `nil`。

```el-signature
export fn parseWikiDeclarationKind(kind: Text): WikiDeclarationKind | nil_t
```

**返回类型**：[`WikiDeclarationKind`](../../../types.md#api-e5dfaf325e21dafbdde3) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：解析函数声明

```el
import { parseWikiDeclarationKind } from "el:tools/wiki/model.el"
let kind = parseWikiDeclarationKind("function")
```

## isNominalWikiDeclarationKind {#api-61adf1770e950010e5ea}

源码：`src/stdlib/tools/wiki/model.el:59` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/model.el#L59)

判断声明种类是否属于名义类型声明（`class`、`interface`、`data`、`enum`）。

```el-signature
export fn isNominalWikiDeclarationKind(kind: Text): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

### 示例：判断类声明

```el
import { isNominalWikiDeclarationKind } from "el:tools/wiki/model.el"
let nominal = isNominalWikiDeclarationKind("class")
```

## wikiCourseLessonRelation {#api-85a374ec8c7b234fadf8}

源码：`src/stdlib/tools/wiki/model.el:77` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/model.el#L77)

返回指定具名课程相邻章节边的关系标识。

```el-signature
export fn wikiCourseLessonRelation(course: Text): Text
```

**返回类型**：[`Text`](../../text/text.md#api-6116e54b075df026a90a)

### 示例：生成课程章节关系标识

```el
import { wikiCourseLessonRelation } from "el:tools/wiki/model.el"

let relation = wikiCourseLessonRelation("basics")
```

## isWikiCourseLessonRelation {#api-fd1a0a734cf6ceb795f4}

源码：`src/stdlib/tools/wiki/model.el:88` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/model.el#L88)

判断关系标识是否属于系统派生的具名课程章节边前缀。

```el-signature
export fn isWikiCourseLessonRelation(relation: Text): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

### 示例：判断具名课程关系标识

```el
import { isWikiCourseLessonRelation, wikiCourseLessonRelation } from "el:tools/wiki/model.el"

let derived = isWikiCourseLessonRelation(wikiCourseLessonRelation("basics"))
```
