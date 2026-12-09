# number/integer-value-domain.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/number.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 整数值域 {#api-fa794f920a34f712b796}

源码：`src/stdlib/number/integer-value-domain.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/integer-value-domain.el#L1)

组合任意精度整数上的有界闭区间。

## IntegerValueDomain {#api-e8af87d0d7085b033514}

源码：`src/stdlib/number/integer-value-domain.el:29` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/number/integer-value-domain.el#L29)

有界整数值域，由若干互不相邻的闭区间组成。端点使用任意精度整数。

```el-signature
export @assign(mode: "shared") class IntegerValueDomain
```

### 示例：合并两段许可的闭区间

```el
import { IntegerValueDomain } from "el:number/integer-value-domain.el"
import { NumericInt } from "el:number/arithmetic.el"
let first = IntegerValueDomain(NumericInt(10), NumericInt(12))
let second = IntegerValueDomain(NumericInt(20), NumericInt(23))
let domain = first.union(second)
console.stdout.writeLine(domain.contains(NumericInt(12)))
console.stdout.writeLine(domain.contains(NumericInt(13)))
```
