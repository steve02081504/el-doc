# collections/arrays/fixed.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 定长数组 {#api-13100f17eb10c3eeca71}

源码：`src/stdlib/collections/arrays/fixed.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/fixed.el#L1)

提供零字段语义基类 FixedLengthArray 与运行期定长连续数组 FixedArray。

## FixedLengthArray {#api-ab863a5172289d982b4c}

源码：`src/stdlib/collections/arrays/fixed.el:31` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/fixed.el#L31)

定长数组的零字段语义基类；直接使用时默认选型为 FixedArray。

```el-signature
export @assign(mode: "shared") class FixedLengthArray<element: type> extends @shared MutableArray<element: element>, @shared Addressable<element: element>
```

**参数**：element 数组元素类型。

**返回值**：对应的定长数组语义基类。

### 示例：指定数值元素类型

```el
import { FixedLengthArray } from "el:collections/arrays/fixed.el"
let Values = FixedLengthArray<element: Number>
```

## FixedArray {#api-8e0808f859fa2f98651f}

源码：`src/stdlib/collections/arrays/fixed.el:54` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/fixed.el#L54)

运行期长度固定的连续数组类型，派生自 FixedLengthArray。

```el-signature
export fn FixedArray<element: type>: type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

**参数**：element 数组元素类型。

**返回值**：对应的运行期定长数组类型。

### 示例：指定数值元素类型

```el
import { FixedArray } from "el:collections/arrays/fixed.el"
let Values = FixedArray<element: Number>
```
