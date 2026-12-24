# 数值与位类型

> 用精确数值算，`1 / 10 + 2 / 10 == 3 / 10` 是 `t`；在采用 binary64 布局的二进制目标上，`F64(0.1) + F64(0.2) == F64(0.3)` 却是 `f`。差别不在精度高低，在你选了哪一种数值类型。

!!! abstract "🎯 读完这页，你能"
    - 说出 `Number` 与 `DitFloat` 各自保证什么，什么时候必须换类型
    - 为数值限定范围，选择近似精度和环绕规则
    - 用 `DitInt`、`DitFloat`、`DitSet` 区分目标数位布局和固定外部编码
    - 判断什么时候该用精确数、目标数位和外部编码

    <span class="el-chip">⏱ 约 10 分钟</span> <span class="el-chip">前置：[值与类型](values.md)</span>

## 一句话结论

==日常计算一律用 `Number`；只有需要固定位宽、固定布局、目标机器浮点或位集合时，才换成别的类型。==

普通有限 `Number` 可以精确表示有理数、圆周率以及定义域内由四则运算和有理次幂得到的值。比如 `1 / 3` 不会被舍入成有限小数，`sqrt(2)` 也可以保留精确值。参见[数值合同](https://github.com/steve02081504/el/blob/master/docs/spec/04-numbers.md)。

## 用 where 限制允许写入的值

```el
let Score: type = Natural where { it <= 100 }
let score: Score = 99
let next = score + 2
```

`Natural` 已经要求非负整数，`where` 再用 `it` 指代待检查的值，把上限设为 100。`next` 可以是 101。如果把它写回 `score`，编译时能确定越界就拒绝，运行时才发现越界则抛出 `RangeError`。参见[类型与写入](../reference/language/types.md#numeric-range-updates)。

??? question "先猜：把 1.5 写进 score 会怎样？"
    它满足上限，却不满足 `Natural` 的整数条件。两层条件都要通过。

## 何时需要近似

```el
import { sqrt } from "el:mathematics/"
let diagonal = sqrt(2)
let bounds = sqrt(2, epsilon: 0.001)
```

对普通数值，第一行计算保留精确的根号二。第二行计算给出包含根号二的闭区间，宽度至多为 0.002。取中点时，最大绝对误差为 0.001。详见[用区间检查精度](../practice/constants.md)。

## 让时钟在十二点后回到一点

```el
let Clock = WrappingInteger<period: 12, origin: 1>
let hour: Clock = 11
console.stdout.writeLine(hour + 3)
```

按[环绕整数](../stdlib/api/modules/number/wrapping-integer.md)的规则，预期输出为 `2`。直接构造时仍须选用 1 到 12 之间的整数。普通加法 `11 + 3` 得到 14。

## 要纯整数，就别自己取整：`Integer` 与 `UnsignedInteger`

`Integer` 是基于 `Digital` 的无界精确整数精化约束（`Digital where { it % 1 == 0 }`），`UnsignedInteger`（与 `Natural` 等价）另外要求值非负。需要机器整数或地址偏移时，使用相应的显式原生类型。

```el
import { Integer, UnsignedInteger } from "el:number/index.el"

let left: Integer = 8
let right: Integer = 2
let quotient = left / right        // 4
let fraction = 7 / 2               // 7/2

let negative = 5 - 6               // -1
```

将结果写回精化目标（例如给 `Integer` 或 `UnsignedInteger` 绑定赋值，或传入对应形参）时才检查精化约束。注意不要在同一底层基类型 `Digital` 的精化声明间做显式重标注强转（例如 `Integer(fraction)` 或 `UnsignedInteger(negative)`）：按规范这属于未定义行为，应先用条件分支检查（如 `fraction % 1 == 0`、`negative >= 0`）再写入目标精化类型。

## 精确离散数与连续近似：`Digital` 与 `Analog`

`Number` 是分层逻辑类型，按静态证据在 `Digital`（精确离散数）与 `Analog`（区间／连续近似）之间委托。与 `Analog` 或宽 `Number` 比较不会直接得到 `Bool`，而是产生待定比较结果 `PendingComparison`，需要用 `in eps` 或 `notin eps` 在给定容差内结算。依赖精确判定的位置（如直接作为 `if` 条件、`..` 范围、默认哈希键）要求 `Digital`，宽 `Number` 与 `Analog` 不提供到 `Bool` 的转换。

## 用 DitInt 固定目标数位宽度

“dit” 是目标表示中的一位。二进制的 dit 是 bit，三进制的一位能放 0、1、2。普通类型工厂不接受覆盖目标基数的参数。

`DitInt(digits, signed, epsilon, overflow)` 的宽度按 dit 计，包含符号所需的容量。设 N 是宽度，R 是目标基数，M = R^N。无符号范围是 0 到 M−1，有符号范围是 −floor(M/2) 到 ceil(M/2)−1。需要更小的值域时可以另加精化条件。移位与旋转也按目标数位，而不是固定二进制位。

```el
let Small = DitInt<digits: 8, signed: f, overflow: "error">
let value = Small(5)
console.stdout.writeLine(value.digitWidth())  // 8
```

这个类型在二进制目标容纳 0…255，在三进制目标容纳 0…6560。固定协议字节和真实 ABI 的布局要另外核对，不能从普通数值对象推断。

## 用 DitFloat 选择浮点布局

`DitFloat(sign_dits, fraction_dits, exponent_dits, exponent_bias, epsilon, overflow)` 同样使用目标基数。`sign_dits` 为 0 或 1；`fraction_dits` 不含正规有效数的首位；`exponent_dits` 至少为 2；`exponent_bias` 是从指数编码中减去的偏置。`epsilon` 与 `overflow` 约束运算，不改变布局。

```el
let Small = DitFloat<sign_dits: 1, fraction_dits: 3, exponent_dits: 4, exponent_bias: 7>
console.stdout.writeLine(Small(4).sqrt().toNumber())  // 2
```

公开构造和同布局算术以最近偶数舍入，支持有符号零、渐进次正规数、无穷和 NaN。两种零数值相等，NaN 无序且不等于自身。有限值的 `toNumber()` 返回**实际存储值**的精确有理数，不保留负零；无穷和 NaN 不能转成有限有理数。布局参数不是精度约束 `epsilon`。要精确算金额或分数，默认用 `Number`。

在二进制目标，`sign_dits: 1, fraction_dits: 52, exponent_dits: 11, exponent_bias: 1023` 对应 binary64 的数值布局；这**不**把 `DitFloat` 对象变成 C ABI 值，也不保证其他基数上的编码相同。在确实读写固定协议时，用 `el:number/digit-float/codec.el` 的 `ExternalFloatFormat`／`ExternalFloatCodec` 指定外部字段。`ExternalFloatFormat.packNumber` 可把精确 `Number` 直接舍入到外部格式，避免先转成 `DitFloat` 再进行第二次舍入。

## 原生浮点是一项目标能力

原生浮点由显式 RIS 声明确定：`@builtin:vome:float:number(exponent: E)` 对应 EIR `float(E)`，不能省略 E。这里的指数是存储宽度层级，宽度为 R^E 个目标数位，不是数值的指数域，也不保证 IEEE 字段、舍入或浮点算术可用。只有具体目标声明支持的操作才成立，不能从“可以存储”推断“可以执行”。需要判断某个精确值能否被某原生类型表示，参见 [原生浮点合同](https://github.com/steve02081504/el/blob/master/docs/spec/native-float.md) 的 `canRepresentExactly`。

## 用 DitSet 保存固定数量的目标数位

`DitSet<size: N>` 保存 N 个目标数位，索引 0 最低。构造非负有限整数时必须精确放得下；当 N 为零时只接受零。移位补零，旋转按宽度回绕。同宽 `+` 和 `-` 分别逐位模加、模减，不进位、不借位；不会修改输入。

```el
let value = DitSet<size: 3>(1)
let combined = value + value
console.stdout.writeLine((combined - value).toNumber())  // 1
```

逐位最小和最大写 `dit_min`、`dit_max`。`DitSet` 不提供 `&`、`|`、`!` 或 `^` 的按位重载；`Number` 的 `^` 仍是乘方。普通集合的对称差是 `Set.symmetricDifference`，固定二进制协议使用自己的表示。详见[为什么 EL 没有异或](why-no-xor.md)。

## 怎么选

| 需求 | 选用的类型或接口 |
| --- | --- |
| 精确分数与大整数 | `Number` |
| 无界整数 | `Integer`、`UnsignedInteger` |
| 固定目标数位的整数 | `DitInt` |
| 固定目标数位布局的浮点与舍入 | `DitFloat` |
| 固定外部浮点编码 | `ExternalFloatFormat`／`ExternalFloatCodec` |
| 原生浮点存储与算术 | 显式 RIS 类型与目标能力 |
| 固定数量数位的独立组合 | `DitSet` |

## 带走这三样

- `Number` 默认精确；目标数位布局用 `DitInt`、`DitFloat` 或 `DitSet`。
- “二进制字节”“目标数位”和“原生 ABI”是不同的合同。
- 组合与撤销用 `dit_add_mod` 与 `dit_sub_mod`；两者只有在二进制中才总相同。

## 下一站：运算符与表达式

> `-2 ^ 2` 等于 `-4` 还是 `4`？为什么 `a & b` 不一定是 `Bool`？

- 主推进：[运算符与表达式](operators.md)：把类型和优先级一起用对，读懂 EL 和别的语言差别最集中的那块。
- 想补 `Number` 字面量与类型注解：[值与类型](values.md)。
