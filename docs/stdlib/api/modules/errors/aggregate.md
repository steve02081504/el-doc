# errors/aggregate.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/errors.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 聚合错误 {#api-e66f80f183c5bfcc024a}

源码：`src/stdlib/errors/aggregate.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/errors/aggregate.el#L1)

表示并行或批量操作中同时发生的多个错误。

## AggregateError {#api-6236efad3ba99fc39eea}

源码：`src/stdlib/errors/aggregate.el:12` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/errors/aggregate.el#L12)

表示并行或批量操作中同时发生的多个错误；子错误按顺序保存在 `errors` 中。

```el-signature
@assign(mode: "copy")
export class AggregateError extends Error
```

### 示例：汇总多个子错误

```el
import { AggregateError } from "el:errors/aggregate.el"
let error = AggregateError(@[Error("error.range")])
```
