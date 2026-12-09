# collections/sequences/remaining-count.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 迭代剩余数量提示 {#api-e4655a7f21eca7c00c98}

源码：`src/stdlib/collections/sequences/remaining-count.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/remaining-count.el#L1)

表达可选的精确剩余数量或可靠边界，不影响实际迭代的终止条件。

## RemainingCountHint {#api-c44d294d4afb4c41d7c7}

源码：`src/stdlib/collections/sequences/remaining-count.el:28` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/remaining-count.el#L28)

描述迭代器剩余的元素数。lower 是非负下界，upper 是可选上界；相等时为精确值。
整个提示为 nil 表示未提供信息。提示只用于规划，实际读取仍以迭代结果为准。

```el-signature
export @assign(mode: "shared") class RemainingCountHint
```

### 示例：消费三项后更新下界和上界

```el
import { RemainingCountHint } from "el:collections/sequences/remaining-count.el"
let hint = RemainingCountHint(5, 10).after(3)
console.stdout.writeLine(hint.lower, " 到 ", hint.upper)
```
