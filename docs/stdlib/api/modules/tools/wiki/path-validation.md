# tools/wiki/path-validation.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/tools.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## Wiki 路径与控制字符校验 {#api-e4404200919ae1e25d95}

源码：`src/stdlib/tools/wiki/path-validation.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/path-validation.el#L1)

统一资源路径、作者手写 Markdown 路径、旧版路由路径与符号路由字段的合法性检查。

## isWikiControlOrSpace {#api-4817578926c0fba5ebef}

源码：`src/stdlib/tools/wiki/path-validation.el:14` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/path-validation.el#L14)

判断字符是否为 ASCII 控制字符、空格或 DEL（`<= ' '` 或 `U+007F`）。

```el-signature
export fn isWikiControlOrSpace(character: Char): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

### 示例：检查单个字符是否为空白或控制字符

```el
import { Char } from "el:text/character.el"
import { isWikiControlOrSpace } from "el:tools/wiki/path-validation.el"

let blank = isWikiControlOrSpace(Char(' '))
```

## hasWikiControlOrSpace {#api-75f081a3b849535fe024}

源码：`src/stdlib/tools/wiki/path-validation.el:25` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/path-validation.el#L25)

判断文本是否包含任何控制字符、空格或 DEL。

```el-signature
export fn hasWikiControlOrSpace(text: Text): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

### 示例：检查文本是否包含非法空白或控制字符

```el
import { hasWikiControlOrSpace } from "el:tools/wiki/path-validation.el"

let invalid = hasWikiControlOrSpace("guide intro.md")
```

## isValidWikiRelativePath {#api-7d1b2e9c5f370ba66595}

源码：`src/stdlib/tools/wiki/path-validation.el:39` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/tools/wiki/path-validation.el#L39)

校验以 `/` 分隔的相对逻辑路径：禁止空路径、保留分隔符、`.`/`..` 段以及控制字符或空格。

```el-signature
export fn isValidWikiRelativePath(path: Text): Bool
```

**返回类型**：[`Bool`](../../language/values.md#api-3f0af31783849ef30c6e)

### 示例：校验 Wiki 相对逻辑路径

```el
import { isValidWikiRelativePath } from "el:tools/wiki/path-validation.el"

let ok = isValidWikiRelativePath("guide/intro.md")
```
