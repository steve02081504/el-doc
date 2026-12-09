# collections/sequences/iteration-step.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 迭代步骤 {#api-e82c6a2f2adf3d6ad9e6}

源码：`src/stdlib/collections/sequences/iteration-step.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/iteration-step.el#L1)



## IterationStep {#api-e4b3e3cc13c7cec14564}

源码：`src/stdlib/collections/sequences/iteration-step.el:17` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sequences/iteration-step.el#L17)

单次迭代的结果。无参构造表示已结束，有参构造表示成功产生一个元素。结束状态与元素值是否为假或 nil 无关。

```el-signature
export fn IterationStep(element: type): type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

### 示例：区分零和结束

```el
import { IterationStep } from "el:collections/sequences/iteration-step.el"
let step = IterationStep<element: Number>(0)
let end = IterationStep<element: Number>()
console.stdout.writeLine(step.value, end.done)
```
