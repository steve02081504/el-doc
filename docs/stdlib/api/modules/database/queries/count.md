# database/queries/count.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/database.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 查询结果计数 {#api-7af40e045344b807a45a}

源码：`src/stdlib/database/queries/count.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/queries/count.el#L1)



## count {#api-bb36ff1e05f72859f418}

源码：`src/stdlib/database/queries/count.el:14` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/queries/count.el#L14)

返回行集合中的行数，包括字段值为 nil 的行。

```el-signature
export fn count(rows: any): Natural
```

**返回类型**：[`Natural`](../../number/integer-types.md#api-463502a3ebd53d95a880)

**参数**：rows 支持 count 属性的有限行集合。

**返回值**：行集合的行数。

### 示例：统计记录数

```el
import { count } from "el:database/queries/count.el"
let rows = @[1, 2, 3]
let total = count(rows)
```
