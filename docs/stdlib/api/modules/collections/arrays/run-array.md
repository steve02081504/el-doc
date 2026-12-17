# collections/arrays/run-array.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 分段数组 {#api-9904f2f461a6ee949c44}

源码：`src/stdlib/collections/arrays/run-array.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/run-array.el#L1)



## RunArray {#api-cdad23305a79ac2e1a50}

源码：`src/stdlib/collections/arrays/run-array.el:34` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/arrays/run-array.el#L34)

固定长度的分段数组。相邻段按 == 合并，要求相等值可互换且相等关系稳定。

```el-signature
export fn RunArray(element: type): type
```

**返回类型**：[`type`](../../../../../reference/language/types.md)

### 示例：将中间三个元素设为 1

```el
let levels = RunArray<element: Number>(8, 0)
levels.fill(2, 5, 1)
```
