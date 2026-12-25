# collections/ranges.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/collections.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 数字范围与下标区间 {#api-3b1fb3ae62fe9f1aa1fc}

源码：`src/stdlib/collections/ranges.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/ranges.el#L1)



## KeyRange {#api-2c7fbbeaf34a09d17c48}

源码：`src/stdlib/collections/ranges.el:67` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/ranges.el#L67)

通用有序键范围，支持左闭右开（`inclusive: f`）与闭区间（`inclusive: t`）。
与 `NumericRange` 共享 `start` / `end` / `inclusive` 字段契约，可直接传入有序容器的 `range(bounds)`。

```el-signature
@assign(mode: "shared") export class KeyRange<key: type>
```

### 示例：构造字符串闭区间键范围

```el
import { KeyRange } from "el:collections/ranges.el"
let bounds = KeyRange<key: Text>("a", "m", inclusive: t)
console.stdout.writeLine(bounds.start, "..=", bounds.end)
```

```text
a..=m
```

## rangeFrom {#api-4bb17c34efec59b88f0c}

源码：`src/stdlib/collections/ranges.el:184` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/ranges.el#L184)

用起点构造开放终点下标区间（从 offset 到容器末尾），或用起点和元素数量构造左闭右开下标区间。

```el-signature
export fn rangeFrom(offset: Digital): OpenEndRange
```

**返回类型**：[`OpenEndRange`](../../types.md#api-066ed04c80e52b20cdbf)

**参数**：offset 非负起始下标。

**参数**：count 可选非负元素数量；省略时表示到目标容器末尾。

**失败与异常**：RangeError 参数或终点超出下标整数的表示区间。

### 示例：从下标一开始取两个元素

```el
import { rangeFrom } from "el:collections/ranges.el"
console.stdout.writeLine(@[10, 20, 30, 40].slice(rangeFrom(1, count: 2)).join(", "))
```

```text
20, 30
```
