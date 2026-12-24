# collections/grids.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/collections.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 二维网格 {#api-596d82bdf449321273ba}

源码：`src/stdlib/collections/grids.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/grids.el#L1)

二维网格相关接口。

## GridPosition {#api-cadb4aa0b8cf6182b66e}

源码：`src/stdlib/collections/grids.el:24` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/grids.el#L24)

可复制的二维整数坐标或位移值，支持加减、取反、相等比较、偏移与边界环绕。

```el-signature
@assign(mode: "copy")
export class GridPosition
```

**失败与异常**：环绕尺寸不是正整数时抛出 RangeError。

### 示例：坐标偏移与环绕

```el
import { GridPosition } from "el:collections/grids.el"
let next = GridPosition(2, 1) + GridPosition(1, -2)
let wrapped = next.wrapped(3, 2)
```

## Grid {#api-4bd5d51097168c2493df}

源码：`src/stdlib/collections/grids.el:53` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/grids.el#L53)

创建元素类型固定的二维网格类型。坐标从零开始，宽高必须是非负整数。

```el-signature
export fn Grid<element: type>: type
```

**返回类型**：[`type`](../../../../reference/language/types.md)

**失败与异常**：非法尺寸或越界访问时抛出 RangeError。

### 示例：使用示例

```el
import { Grid } from "el:collections/grids.el"
let NumberGrid = Grid<element: Number>
let grid = NumberGrid(2, 3, 0)
grid[1, 2] = 7
let value = grid[1, 2]
```
