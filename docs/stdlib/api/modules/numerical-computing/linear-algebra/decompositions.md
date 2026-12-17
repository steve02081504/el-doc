# numerical-computing/linear-algebra/decompositions.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/numerical-computing.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 实数矩阵分解与最小范数解 {#api-79aa10645d50bb4d6488}

源码：`src/stdlib/numerical-computing/linear-algebra/decompositions.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/linear-algebra/decompositions.el#L1)



## leastSquaresMinimumNorm {#api-774a72f5037391eb7447}

源码：`src/stdlib/numerical-computing/linear-algebra/decompositions.el:213` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/linear-algebra/decompositions.el#L213)

用截断奇异值分解求实数矩阵的最小范数最小二乘解。每列右端项独立求解。

```el-signature
@bounded(sizes: {m: input.matrixShape.rows, k: input.matrixShape.columns, b: right.matrixShape.columns}, time: O(maxSweeps * (m + k)^3 + m * k * b), memory: O((m + k) * (m + k + b)))
export fn leastSquaresMinimumNorm(borrow input: Matrix, borrow right: Matrix, policy: NumericsPolicy = NumericsPolicy(), maxSweeps: Number = 100): MinimumNormLeastSquaresResult
```

**返回类型**：[`MinimumNormLeastSquaresResult`](../../../types.md#api-ba594eca3324fbfdfd97)

**复杂度预算（声明值，未验证）**：时间 `O(maxSweeps * (m + k)^3 + m * k * b)`；空间 `O((m + k) * (m + k + b))`

规模：`m = input.matrixShape.rows`、`k = input.matrixShape.columns`、`b = right.matrixShape.columns`

**参数**：input 系数矩阵，允许欠定或秩不足。

**参数**：right 右端项矩阵，行数须与系数矩阵相同。

**参数**：policy 只保留严格大于阈值的奇异值。阈值取绝对容差与相对容差乘最大奇异值两者的最大值。

**参数**：maxSweeps 奇异值分解的最大扫描次数。

**返回值**：解矩阵、保留的数值秩和实际使用的阈值。

### 示例：把一个测量值分给两个等价变量

```el
import { leastSquaresMinimumNorm, matrix, col, WorkingFloat } from "el:numerical-computing/"
let design = matrix(WorkingFloat) { 1, 1 }
let target = col<element: WorkingFloat>(@[2])
let fit = leastSquaresMinimumNorm(design, target)
```
拟合解的两项均近似为 1，保留秩为 1。
