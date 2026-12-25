# geometry/rect.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/geometry.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 二维轴对齐矩形 {#api-b21ae8d8659a058e825a}

源码：`src/stdlib/geometry/rect.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/rect.el#L1)

提供以 `Point2` 为原点、宽与高为跨度的共享二维矩形值类型。

## Rect2 {#api-5f7999cfa5b81cb5a8cf}

源码：`src/stdlib/geometry/rect.el:19` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/geometry/rect.el#L19)

二维轴对齐矩形值类型，使用左上原点 `Point2` 与宽高 `width`、`height`。

```el-signature
export @assign(mode: "copy") class Rect2
```

### 示例：判断点是否位于矩形内

```el
import { Point2, Rect2 } from "el:geometry/"
let rect = Rect2(10, 20, 100, 50)
let hit = rect.contains(Point2(25, 30))
```
