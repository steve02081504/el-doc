# numerical-computing/exact-solve.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/numerical-computing.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 精确线性求解 {#api-0443720891bbd1231eb3}

源码：`src/stdlib/numerical-computing/exact-solve.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/exact-solve.el#L1)

使用精确 Number 算术通过消元求解方阵线性系统，接受多列右端项，并对形状不匹配、非有限输入和奇异系统分别报错。

## solve {#api-6f0056070dbd04cf6e3a}

源码：`src/stdlib/numerical-computing/exact-solve.el:76` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/exact-solve.el#L76)

用精确 Number 消元求解方阵系统 A X = B；不使用浮点主元阈值。

```el-signature
@bounded(sizes: {m: input.matrixShape.rows, k: input.matrixShape.columns, b: right.matrixShape.columns}, time: O(m * k * (k + b) * n^4), memory: O(m * (k + b) * n))
export fn solve(borrow input: Matrix, borrow right: Matrix): Matrix
```

**返回类型**：[`Matrix`](../../types.md#api-621bba5091173b4178ef)

**复杂度预算（声明值，未验证）**：时间 `O(m * k * (k + b) * n^4)`；空间 `O(m * (k + b) * n)`

规模：`m = input.matrixShape.rows`、`k = input.matrixShape.columns`、`b = right.matrixShape.columns`

**参数**：input 方阵 A，按借用读取。

**参数**：right rank-2 右端项 B，行数须与 A 相同，可含多列。

**返回值**：与 right 同列数的解矩阵 X。

**失败与异常**：ShapeError 当 A 非方阵或 B 形状不匹配时抛出。

**失败与异常**：NonFiniteInput 当输入包含非有限元素时抛出。

**失败与异常**：NumericallySingular 当消元步骤找不到非零主元时抛出。

### 示例：求解二元线性系统

```el
let solution = solve(@(3, 1; 1, 2), @(9; 8))
```
示例展示接口用法；未运行验证。
