# 在不同领域选用常量

> `299792458`、`9.80665` 和实验测得的引力常数，都是数字；它们代表的确定程度却不同。

!!! abstract "🎯 做完这页，你能"
    - 按用途找到天文、地球测量、化学、电子学、热学和数学常量
    - 判断一个常量是定义值、测量值、公式计算值还是数学近似值，并说出它能不能更准
    - 用区间宽度检查数学近似满足的精度要求

    <span class="el-chip">⏱ 约 12 分钟</span> <span class="el-chip">前置：[带单位算距离和速度](units.md)</span>

## 先按领域挑单位

!!! note "源码与验证状态"
    名称依据 `el:units/` 与 `el:mathematics/` 的标准库导出。示例按源码接口静态核对，尚未用 EL 工具链编译或运行。

单位是量值的尺度与量纲；它们本身不表示一次测量有多准确。单位按定义比例换算，例如天文单位按固定米数定义；天文观测得到的距离仍可能带测量误差。下面列出各领域的常用入口；完整符号与合同见对应 API 页：

| 领域 | 单位 | 常见用途 |
| --- | --- | --- |
| 天文学与地球测量 | `astronomicalUnit`、`lightYear`、`julianYear`、`parsec`、`wgs84SemiMajorAxis`、`nominalSolarLuminosity` | 行星／恒星距离、天文时间、地球参考椭球和太阳名义光度；[天文 API](../stdlib/api/modules/units/astronomy.md) |
| 声学 | `standardTuningA4`、`hertz` | A4 标准音高及频率；[参考量 API](../stdlib/api/modules/units/references.md) |
| 实验室日常单位 | `litre`、`millilitre`、`tonne`、`hectare` | 体积、质量、面积；[常用单位 API](../stdlib/api/modules/units/everyday.md) |
| 百分比与比例 | `percent`、`basisPoint` | 比例与基点；[常用单位 API](../stdlib/api/modules/units/everyday.md) |
| 字节量 | `byte`、`kibibyte`、`mebibyte`、`gibibyte`、`tebibyte`、`pebibyte`、`exbibyte` | 固定比例的普通带单位量；[基础单位 API](../stdlib/api/modules/units/builtins.md) |
| 目标数位容量 | `dit`、`kd`、`md`、`gd`、`td`、`pd`、`ed` | 编译目标基数相关的容量单位，也用于 `FileSize`；[目标数位 API](../stdlib/api/modules/units/dits.md) |
| 粒子与热学 | `electronvolt`、`electronMass`、`electronMassStandardUncertainty`、`stefanBoltzmannConstant` | 能量、粒子质量、辐射计算；[实验室常量 API](../stdlib/api/modules/units/laboratory.md) |

单位可参与乘除和换算，例如光年可以转换成米；不要把“单位换算精确”误当作“原始观测精确”。

## 常量分为四类

四类的差别不在数字好不好看，而在数字怎么来的、还能不能更准。

| 类别 | 例子 | 用的时候要记住 |
| --- | --- | --- |
| 定义值／约定值 | `speedOfLight`、`standardGravity` | 按定义固定，换算和基准可以复现 |
| 测量参考值 | `gravitationalConstant` | 带标准不确定度，多打小数位不会更准 |
| 公式计算值 | `planckLength` | 由公式导出，受输入量的不确定度影响 |
| 数学近似值 | `exp(1, epsilon: epsilon)` | 返回包围区间，半宽至多为 `epsilon` |

### 定义值与约定值

有些数值由定义固定，例如 `speedOfLight`（米每秒）和 `planckConstant`（焦耳秒）；`standardGravity` 是规定的标准重力加速度。`standardAtmosphericPressure` 是标准大气压，`standardStatePressure` 是标准状态压强。它们适合定义清楚、可复现的换算或基准。

### 测量参考值

`gravitationalConstant` 带有实验测量的不确定度，可以通过 `gravitationalConstantStandardUncertainty` 查到相应的标准不确定度。电子质量也有一对这样的名字，分别是 `electronMass` 和 `electronMassStandardUncertainty`。

### 公式计算值

`reducedPlanckConstant`、`planckLength`、`planckTime`、`planckMass` 和 `planckTemperature` 都可以直接参与运算。比如 `planckTime` 等于 `planckLength / speedOfLight`。普朗克长度的公式用到了实验测得的引力常量，因此普朗克时间也受这项测量的不确定度影响。

### 数学常量与近似区间

看声明就能判断怎么用。名为 `tau`、`goldenRatio`、`standardNormalDensityAtZero` 和 `equalTemperedSemitoneRatio` 的值可以直接读取。例如半周的弧度数是 `tau / 2`。要给自然对数的底指定精度，调用 `exp(1, epsilon: epsilon)`，它返回包含真值的区间。完整列表见[数学常量 API](../stdlib/api/modules/mathematics/functions/constants.md)。

## 用区间检查精度

```el
import { exp, sqrt } from "el:mathematics/"

let loose = exp(1, epsilon: 1e-6)
let tight = exp(1, epsilon: 1e-12)
let diagonal = sqrt(2, epsilon: 1e-12)
console.stdout.writeLine(loose.upper - loose.lower <= 2e-6)
console.stdout.writeLine(tight.upper - tight.lower <= 2e-12)
console.stdout.writeLine(diagonal.lower ^ 2 <= 2 & diagonal.upper ^ 2 >= 2)
```

三次判断的预期结果都为真。前两行检查区间的宽度。取区间中点作为估计值时，误差至多是宽度的一半，所以要求误差不超过 `1e-6` 时，宽度可以达到 `2e-6`。第三行检查单位正方形的对角线长度。两个端点都为正，平方后应该把 2 夹在中间。

??? question "把 1e-6 改成 1e-12，打印出来的小数会多六位吗？"
    不一定。这里的 `epsilon` 要求计算给出足够窄的区间。打印几位小数取决于输出格式。

!!! warning "算得更细，不等于知道得更准"
    缩小计算误差无法消除原始测量的不确定度。报告结果时应把两者分开。

??? question "合上页面：说出一个定义值和一个测量值，并说明后者为什么不能靠多打印几位变准。"
    提示：定义值按定义固定，测量值带标准不确定度。答案：`speedOfLight` 是定义值，`gravitationalConstant` 是测量参考值；多打印小数位不会缩小不确定度，报告结果要保留来源和误差。

## 带走这三样

- 单位换算本身可以很精确，但原始观测的精度由测量决定。
- 定义值、测量值、公式计算值和数学近似值的确定程度不同，不能只看小数位。
- `epsilon` 限制计算误差；测量不确定度要另外报告。

## 下一站：[矩阵与数值脚本](numerics.md)

> 精确有理数和浮点阈值是两条判断路径。把它们放进同一个方程组求解器时，结论能互相替代吗？

- 主推进：[矩阵与数值脚本](numerics.md)：用矩阵解方程组，分清精确消元与按阈值拒绝。
- 想按领域查更多常量：[单位 API](../stdlib/api/modules/units/astronomy.md) 按领域列出入门单位；[物理常量 API](../stdlib/api/modules/units/constants.md) 与[实验室常量 API](../stdlib/api/modules/units/laboratory.md) 查公式、参数误差单位和失败条件。
- 想回看量值基础：[带单位算距离和速度](units.md) 与[用带单位的量做物理计算](physics.md)。
