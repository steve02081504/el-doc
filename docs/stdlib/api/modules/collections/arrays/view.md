# collections/arrays/view.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 数组区间视图 {#api-3ba608f58101bc615e6d}

源码：`src/stdlib/collections/arrays/view.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/view.el#L1)

在不复制元素的情况下，按逻辑下标读取数组区间。

## ArrayView {#api-f042f31fd4dfb657ab46}

源码：`src/stdlib/collections/arrays/view.el:41` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/view.el#L41)

数组区间的只读视图。可直接用 for 遍历，查找与 enumerate 返回的下标从视图起点算起。

```el-signature
export fn ArrayView(element: type): type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

### 示例：只遍历下标一和二

```el
import { ArrayView } from "el:collections/arrays/view.el"
let values = @[10, 20, 30, 40]
let middle = ArrayView<element: Number>(values, 1..3)
for (let value in middle) console.stdout.writeLine(value)
```
