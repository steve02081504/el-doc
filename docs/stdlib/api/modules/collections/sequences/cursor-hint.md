# collections/sequences/cursor-hint.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 可选游标提示的转发 {#api-a81c0f65f6d1a7c7b9c4}

源码：`src/stdlib/collections/sequences/cursor-hint.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/cursor-hint.el#L1)



## cursorRemainingHint {#api-b6ea34edfe944e4c9981}

源码：`src/stdlib/collections/sequences/cursor-hint.el:14` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/cursor-hint.el#L14)

查询普通游标的可选提示。旧游标没有该成员时视为未知，不调用 next。

```el-signature
export fn cursorRemainingHint(cursor): RemainingCountHint | nil_t
```

**返回类型**：[`RemainingCountHint`](remaining-count.md#api-c44d294d4afb4c41d7c7) | [`nil_t`](../../language/values.md#api-86357ad50ef0535f6333)

### 示例：不取元素就查看数组游标的剩余数量

```el
import { cursorRemainingHint } from "el:collections/sequences/cursor-hint.el"
let cursor = @[10, 20].iterator()
let hint = cursorRemainingHint(cursor)
if (hint isnot nil_t) console.stdout.writeLine(hint.exact)
```
