# collections/representations/soa.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 逻辑数组的拆列载体和有限域秩数组 {#api-d0bc320bb2b010ce7794}

源码：`src/stdlib/collections/representations/soa.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/representations/soa.el#L1)



## SoA {#api-648b27c739fada754a39}

源码：`src/stdlib/collections/representations/soa.el:308` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/representations/soa.el#L308)

按完整字段槽拆分可重建的公开值记录。列视图只读，借出期间允许原位改值，禁止改变行数或移动列。

```el-signature
@arrayLiteral @valueDomain(subject: "indexed_sequence", storage: "isolated") @assign(mode: "shared")
export class SoA<element: type> extends @shared MutableArray<element: element>, @shared ArrayViewSource
```

### 示例：读取同一列

```el
import { SoA } from "el:collections/representations/soa.el"
@assign(mode: "copy") class Sample { let active: Bool }
let rows: Sample[] via SoA<Sample> = @[]
let active = rows.columns.column<Bool>("active")
```
