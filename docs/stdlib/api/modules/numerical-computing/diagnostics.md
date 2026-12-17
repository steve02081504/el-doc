# numerical-computing/diagnostics.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/numerical-computing.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 数值求解诊断 {#api-fc9691112daee7143abd}

源码：`src/stdlib/numerical-computing/diagnostics.el:15` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/diagnostics.el#L15)

返回浮点求解结果、实际方法与阈值判定，以及按右端项计算的残差诊断。

<span id="api-90f3bafe179eee9379d1"></span>

## solveDiagnostic~dense {#api-e0ab268d3c4c908e5d38}

源码：`src/stdlib/numerical-computing/diagnostics.el:214` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/diagnostics.el#L214)

用 WorkingFloat 稠密 LU 求解并返回残差与主元阈值诊断。

```el-signature
@bounded(sizes: {m: b.matrixShape.rows, bcols: b.matrixShape.columns, k: a.matrixShape.columns}, time: O((m + k)^2 * (m + k + bcols)), memory: O((m + k) * (m + k + bcols)))
export fn solveDiagnostic(a: Matrix, b: Matrix, policy: NumericsPolicy = NumericsPolicy(), estimate: Bool = f): SolveReport
```

**返回类型**：[`SolveReport`](../../types.md#api-cdf1898479477137a49b)

**复杂度预算（声明值，未验证）**：时间 `O((m + k)^2 * (m + k + bcols))`；空间 `O((m + k) * (m + k + bcols))`

规模：`m = b.matrixShape.rows`、`bcols = b.matrixShape.columns`、`k = a.matrixShape.columns`

**参数**：a 方阵系数矩阵。

**参数**：b rank-2 右端项。

**参数**：policy 浮点容差策略。

**参数**：estimate 默认关闭。开启后复用 LU 分解，每阶额外求解一个单位右端项，估计无穷范数条件数。

**返回值**：含解、重算残差、每列后向误差、方法、阈值与尺度的报告。

### 示例：读取诊断报告中的残差范数

```el
// @external a: Tensor<element: WorkingFloat>, b: Tensor<element: WorkingFloat>
let report = solveDiagnostic(a, b)
let residualMagnitude = report.residualNorm
```

## leastSquaresDiagnostic {#api-5db73d0f1734381d6751}

源码：`src/stdlib/numerical-computing/diagnostics.el:283` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/numerical-computing/diagnostics.el#L283)

用 WorkingFloat 列主元 QR 求最小二乘解并返回残差与秩阈值诊断。

```el-signature
@bounded(sizes: {m: b.matrixShape.rows, bcols: b.matrixShape.columns, k: a.matrixShape.columns}, time: O((m + k)^2 * (m + k + bcols)), memory: O((m + k) * (m + k + bcols)))
export fn leastSquaresDiagnostic(a: Matrix, b: Matrix, policy: NumericsPolicy = NumericsPolicy(), estimate: Bool = f): SolveReport
```

**返回类型**：[`SolveReport`](../../types.md#api-cdf1898479477137a49b)

**复杂度预算（声明值，未验证）**：时间 `O((m + k)^2 * (m + k + bcols))`；空间 `O((m + k) * (m + k + bcols))`

规模：`m = b.matrixShape.rows`、`bcols = b.matrixShape.columns`、`k = a.matrixShape.columns`

**参数**：a rank-2 系数矩阵，行数不得少于列数。

**参数**：b rank-2 右端项，行数须与 a 相同。

**参数**：policy 浮点容差策略。

**参数**：estimate 默认关闭。开启后复用 QR 分解，按方程数逐列求解，估计伪逆无穷范数与系数范数之积。

**返回值**：含解、重算残差、每列驻点残差和归一化数据残差、方法、阈值与尺度的报告。

### 示例：查看最小二乘残差

```el
// @external a: Tensor<element: WorkingFloat>, b: Tensor<element: WorkingFloat>
let report = leastSquaresDiagnostic(a, b)
let residualMagnitude = report.residualNorm
```
