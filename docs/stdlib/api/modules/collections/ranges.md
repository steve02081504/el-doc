# collections/ranges.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/collections.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 数字范围与下标区间 {#api-3b1fb3ae62fe9f1aa1fc}

源码：`src/stdlib/collections/ranges.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/ranges.el#L1)



## rangeFrom {#api-4bb17c34efec59b88f0c}

源码：`src/stdlib/collections/ranges.el:148` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/ranges.el#L148)

用起点和元素数量构造左闭右开下标区间，保留静态已知的数量。

```el-signature
export fn rangeFrom(offset: Digital, count: Digital)
```

**参数**：offset 非负起始下标。

**参数**：count 非负元素数量。

**失败与异常**：RangeError 参数或终点超出下标整数的表示区间。

### 示例：从下标一开始取两个元素

```el
import { rangeFrom } from "el:collections/ranges.el"
console.stdout.writeLine(@[10, 20, 30, 40].slice(rangeFrom(1, count: 2)).join(", "))
```

```text
20, 30
```
