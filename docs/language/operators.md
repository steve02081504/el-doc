# 运算符与表达式

> `-2 ^ 2` 打印 `-4`，`7 & 8` 打印 `8`。两个结果都不是笔误——EL 的运算符按类型分派。

!!! abstract "🎯 读完这页，你能"
    - 说清 `&`／`|` 返回什么，为什么不一定是 `Bool`
    - 避开从别的语言带来的 `&&`、`||`、`?:`、`**`
    - 写出乘方、范围、空值合并与复合赋值的正确形式
    - 声明运算符重载，并知道重载管不到什么

    <span class="el-chip">⏱ 约 12 分钟</span> <span class="el-chip">前置：[值与类型](values.md)</span>

## 一句话结论

==同一个符号在不同类型上可以是完全不同的操作；先看接收者类型，再读符号。==

`^` 在 `Number` 上是乘方，`DitSet` 不提供这个运算符；`&`／`|` 默认是短路逻辑，选中显式值重载时，右侧何时求值由重载的参数模式决定。

## `&` 与 `|` 返回原值，不是 `Bool`

```el
console.stdout.writeLine(7 & 8)    // 8：左侧真，取右值
console.stdout.writeLine(7 | 8)    // 7：左侧真，取左值
console.log.value(f & 8)         // f：左侧假，保留左值
console.log.value(f | 8)         // 8：左侧假，取右值

let selected = 3 & 4
console.stdout.writeLine(selected)   // 4，结果不是 t
```

规则是：`L & R` 在 `L` 为真时求 `R` 并取它，否则取 `L`；`L | R` 在 `L` 为真时取 `L`，否则求 `R` 并取它。结果类型是各可能分支的合流类型。

- 不要假设 `a & b` 是 `Bool`。两个操作数都是 `Bool` 时结果恰好仍是 `Bool`；当它们是 Number 或 Text 时，结果保留它们的类型。
- 需要真值时，条件上下文会把结果按条件转换判定；不要手工去“归一”。

没有 `&&` 和 `||`：

```el
let ready = t
let healthy = f

if (ready & healthy) {
	console.stdout.writeLine("start")
}
// if (ready && healthy) { }   // 词法错误：&& 不是 EL 的运算符
```

也没有三目运算符，条件取值统一用 `if` 表达式：

```el
let ready = t
let label = if (ready) { "on" } else { "off" }
console.stdout.writeLine(label)   // on
```

!!! example "动手 30 秒"
    把 `3 & 4` 换成 `f & 4` 再跑。打印 `f` 而不是 `4`，因为 `&` 返回的是被选中的那个操作数。

## 乘方 `^`：右结合，且压过前缀负号

??? question "先猜：`2 ^ 3 ^ 2` 从左往右算，会得到 `64` 吗？"
    不会。`^` 右结合，所以是 `2 ^ (3 ^ 2)`，得 `512`。这条规则对所有类型一致：`a & b ^ c` 按 `a & (b ^ c)` 分组，`-2 ^ 2` 则是 `-(2 ^ 2)`。

```el
console.stdout.writeLine(2 ^ 10)     // 1024
console.stdout.writeLine(2 ^ 3 ^ 2)  // 512，等于 2 ^ (3 ^ 2)
console.stdout.writeLine(-2 ^ 2)     // -4，等于 -(2 ^ 2)
console.stdout.writeLine(2 ^ -3)     // 0.125，右侧允许带符号
```

- 没有 `**` 和 `**=`：写 `x ** 2` 得不到乘方。
- 逐位最小、最大、模加和模减用标准库函数，见[为什么 EL 没有异或](why-no-xor.md)。
- `^=` 展开为 `target = target ^ rhs`，目标只定位一次、右侧求值一次。

## 比较看内容，身份看对象

`==`／`!=` 走类型的相等重载，`===`／`!==` 比较对象身份，任意两类型均可对称比较。对共享对象，指向同一实例时 `===` 为真，独立实例为假；对复制类型（`copy`），`===` 比较优化后的实际存储槽位，不能依赖 `a === b` 为假来区分副本：

```el
@assign(mode: "shared")
class Counter {
	let value = 0
}

let first = Counter()
let same = first
let another = Counter()

console.log.value(first === same)    // t：指向同一个共享对象
console.log.value(first === another) // f：两个独立对象
```

`is` 与 `isnot` 做类型判断，右侧只接一个类型原子；联合类型必须加括号：

```el
let value: Number | Text = 72

if (value is Number) {
	console.stdout.writeLine(value + 1)   // 73
}

console.log.value(value is (Number | Text))           // t
console.log.value(value isnot Number | value is Text) // f：等价于 (value isnot Number) | (value is Text)
```

- `a isnot X | b` 里的 `|` 是逻辑或，不是类型联合；类型联合只能出现在括号里，或是不含 `|` 的单个类型原子。
- 关系运算符不可链式：`a < b < c` 报错，要写 `a < b & b < c`。
- 标准 Text 与 Number 没有混合比较：`"2" == 2` 走异类后备得到假而不报错；顺序比较需要合法重载，不要依赖字符编码。
- `<=>` 返回三路比较结果，要继续与 `0` 比较才能用。

## 范围 `..` 与 `..|`

`start..end` 是左闭右开范围，`start..|end` 是左闭右闭范围，都按整数步长 `+1` 前进：

```el
for (let i in 0..3) {
	console.stdout.writeLine(i)    // 0 1 2
}
for (let i in 0..|3) {
	console.stdout.writeLine(i)    // 0 1 2 3
}
```

- 边界各求值一次，创建范围后不随外部绑定变化；范围值可以保存、传递、重复迭代。
- 不自动倒序，也不会补上没被步进命中的端点：`0.5..|2` 只产生 `0.5` 和 `1.5`。
- 两个方向都不可连续结合：`0..2..4` 是语法错误，要分别加括号。
- 数字范围也用作数组的轴切片，规则与迭代一致。

## 缺值时用 `?` 选择备用值

下面的例子使用内建规则。只有 `nil` 会触发备用值，`f` 会保留下来。

```el
let maybe: Text | nil_t = nil
console.log.value(maybe ? "fallback")   // "fallback"

let box: Text | nil_t = nil
console.log.value(box?.count)            // nil：接收者缺失，整个后缀链短路

let name: Text | nil_t = nil
name ?= "anonymous"
console.log.value(name)                  // "anonymous"
```

- `a ? b` 在 `a` 是 `nil` 时求 `b`，否则取 `a`；右侧只在需要时求值。`f ? b` 得 `f`。
- `a?.b` 在 `a` 是 `nil` 时短路整个后缀链并得 `nil`；否则与普通成员访问相同。
- 可选下标写 `a?[i]`，可选调用写 `callback?(x)`。接收者缺失时，连下标或实参也会跳过。
- `a?.b?.c = 1` 遇到受保护的位置缺失时跳过写入。只有 `let` 声明路径可以补齐中间对象。
- `?` 的优先级低于 `&`、高于 `|`；`?=` 是条件赋值，只在目标为 `nil` 时写。

## `|=` 与 `&=`：按条件写回

它们对应逻辑 `|`／`&` 的短路写回：目标只读取一次，右侧只在真的要写时才求值，写回值与表达式结果都取被选中操作数的原值。

```el
let flag = f
flag |= "yes"     // 目标是假值 → 求右侧 "yes" 并写回，表达式值也是 "yes"
flag &= "again"   // 目标现在是真值 → 求右侧 "again" 并写回
```

若 `|=` 或 `&=` 选中了显式值重载或复合赋值重载，右侧按所选参数模式求值，再写回结果。

## 复合赋值：目标只定位一次，右侧只求值一次

复合赋值覆盖 `+=`、`-=`、`*=`、`/=`、`%=`、`&=`、`|=`、`^=`、`<<=`、`>>=`、`?=`。左侧必须是可赋值目标，目标只定位一次，内建条件赋值仅在写入时求右侧。

```el
let savings = 10
savings += 5
savings -= 3
console.stdout.writeLine("余额：", savings, " 元") // 余额：12 元

let ticketNumber = 0
console.stdout.writeLine(++ticketNumber) // 1：先生成下一张排队号码，再显示
console.stdout.writeLine(ticketNumber++) // 1：先显示当前号码，再生成下一张
console.stdout.writeLine(ticketNumber)   // 2
```

第一段是一份微型账本：原有 10 元，存入 5 元，再花掉 3 元。`savings += 5` 相当于把加法结果存回 `savings`。号码例子则用来比较前缀与后缀的取值时机。

`++`／`--` 是 `v = v + 1`／`v = v - 1` 的赋值糖，不是新的算术规则；目标必须是可赋值绑定、可写类成员或可读写下标，`const` 目标报定位错误。

## 记不住优先级时，查这张表

从低到高排列，级别沿用[语法标准](https://github.com/steve02081504/el/blob/master/docs/spec/12-syntax.md)。

| 级 | 运算符 | 结合性 |
| --- | --- | --- |
| 1 | `=` `:=` `+=` `-=` `*=` `/=` `%=` `&=` `\|=` `^=` `<<=` `>>=` `?=` | 右结合；赋值，左侧须为可赋值目标。[直接换值](../reference/language/assignment-semantics.md#direct-rebinding)用于绑定或直接引用的槽位。 |
| 3 | `\|` | 左结合；逻辑或，短路。 |
| 4 | `?` | 左结合；空值合并，短路。 |
| 6 | `&` | 左结合；逻辑与，短路。 |
| 6.5 | 空格应用 `f x y` | 一次调用，算术和比较先于实参分组。 |
| 7 | `==` `!=` `===` `!==` | 左结合；相等与对象身份比较。 |
| 8 | `<` `>` `<=` `>=` `<=>` `is` `isnot` `in` `notin` `matches` `notmatches` | 不可链式使用。 | |
| 8.5 | `..` `..\|` | 不结合；范围。 |
| 8.75 | `<<` `>>` | 左结合；移位。 |
| 9 | `+` `-` | 左结合；加减。 |
| 10 | `*` `/` `%` | 左结合；乘除取余。 |
| 10.5 | 前缀 `-` `+` `!` | 右结合；指数高于符号。 |
| 11 | `^` | 右结合；普通重载运算符。 |
| 12 | 前缀 `++` `--`、`let` `del` | 右结合。 |
| 14 | `()` `[]` `.` `?.` `?[]` `?()` `::` 后缀 `++` `--` | 左结合；调用、下标、成员和后缀运算。 |

## 运算符重载 {#operator-overloading}

运算符是普通重载：声明成成员时左侧是 `this`，声明成自由函数时左操作数就是第一个参数。候选来自类内成员、调用处词法可见的类外声明，以及操作数类型定义模块导出的关联声明，去重后按普通重载规则选择；并列报歧义，不按声明顺序或导入顺序偏袒（OP-3、OP-15）。

```el
@assign(mode: "copy")
class Vec2 {
	let x: Number = 0
	let y: Number = 0

	constructor(x: Number = 0, y: Number = 0) {
		init this
		this.x = x
		this.y = y
	}

	operator +(rhs: Vec2): Vec2 {
		return Vec2(this.x + rhs.x, this.y + rhs.y)
	}

	operator -(): Vec2 {
		return Vec2(-this.x, -this.y)
	}

	operator ==(rhs: Vec2): Bool {
		return (this.x == rhs.x) & (this.y == rhs.y)
	}
}

let sum = Vec2(1, 2) + Vec2(3, 4)
console.stdout.writeLine(sum.x)             // 4
console.log.value(-sum == Vec2(-4, -2))     // t
```

同名的类外声明把左操作数写成普通参数：

```el
// @external Vec2: type
operator +(lhs: Vec2, rhs: Number): Vec2 {
	return Vec2(lhs.x + rhs, lhs.y)
}
```

运算符的优先级和结合性由符号本身固定，重载不能改；能改的是求值方式和结果类型。

### 可以重载哪些

| 形式 | 声明写法 | 说明 |
| --- | --- | --- |
| 二元 | `operator +(rhs: T): T`；类外 `operator +(lhs: T, rhs: U)` | 用符号自身的优先级与结合性 |
| 一元 | `operator -()`、`operator !()` | 前缀 |
| 自增自减 | `operator++()`、`operator--()`（后置）；`++operator()`、`--operator()`（前置） | 返回值由声明决定，不强制返回自身 |
| 下标 | `operator[](index: Number): T` 读；`operator[]=(index: Number, value: T)` 写 | 接收者、下标、右侧各求值一次 |
| 调用 | `operator()(x: Number): T` | 让对象像函数一样被调用 |
| 赋值 | `operator =(rhs: T)` | 初始化不调用，之后赋值已构造对象时才调用 |
| 转换 | `operator Text(): Text`（显式）、`implicit operator Text(): Text`（隐式） | 默认只允许源码明确请求 |
| 字面量 | `operator number(...)`、`operator""(...)`、`operator@[](...)` | 标准库字面量协议的入口 |

写入下标使用独立的 `operator[]=(index, value)` 声明。`?`、`?=`、`&=`、`|=` 同样可以重载。`===`／`!==` 的身份比较与 `is`／`isnot` 的类型判断不能被重载；`&&`、`||`、`~` 本来就不是 EL 运算符，也没有对应重载。

`&` 和 `|` 默认按逻辑短路。选中显式值重载时看右参数的声明。普通参数在调用前求值，`lazy` 参数首次读取时才求值。`?` 和 `?=` 也遵循这条[重载规则](../reference/language/expressions.md#optional-access)。

### 转换默认是显式的

`operator Text()` 这类转换只在明确请求时使用，例如 `Text(value)`；要在普通参数、赋值和运算中自动参与，声明时加 `implicit`。隐式构造器同理：

```el
@assign(mode: "copy")
class Money {
	let cents: Number = 0

	implicit constructor(cents: Number) {
		init this
		this.cents = cents
	}

	operator Text(): Text {
		return "$" + Text(this.cents)
	}
}

fn describe(value: Money) {
	console.stdout.writeLine(value)
}

describe(350)                       // $350：Number 经 implicit 构造器转成 Money
console.stdout.writeLine(Money(5))  // $5：参数转换请求 operator Text
```

一条普通转换路径最多一层用户转换；显式与隐式转换同时可用时按适用程度选择，并列报歧义，不按库名或声明顺序猜（OP-10）。

### 在作用域里临时换掉符号

`let operator * = ...` 把某个二元值运算绑定成当前作用域里的普通可调用值，只影响该作用域的值运算，退出即恢复；身份比较、短路和赋值的语法含义不变：

```el
fn multiply(left: Number, right: Number): Number => left * right

fn twice(value: Number): Number {
	let operator * = (left: Number, right: Number) => multiply(multiply(left, right), 2)
	return value * 3        // 调用上面的绑定，得到 30
}

console.stdout.writeLine(twice(5))
```

`fn` 和 `let` 声明都能自指，`let operator` 也一样：若把上面的 lambda 写成 `left * right * 2`，其中的 `*` 会再次调用当前绑定，造成无限递归。这里把普通乘法放在外层的 `multiply` 中；它按定义处的词法作用域解析 `*`，不受调用处的局部重载影响。

### 重载的边界

- 重载不授予数学性质：`+` 就是一次普通调用，不意味着交换律、结合律或纯性。
- 重载按声明签名选择；不要指望“左边是 `Text` 就把右边转成文本”（OP-2），需要时显式写 `Text(value)`。
- `<=>` 的结果要能继续使用：Number 的 `<=>` 返回 Number，自定义类型返回 `Comparison`，与 `0` 比较或取三路结果（OP-8）。
- 显式 `operator =` 可返回 `this`、代理或 `nil`；后续使用仍遵守复制、借用与生命周期规则。

## Number 的逐位运算用标准库函数

对 `Number`，`&` 和 `|` 是逻辑运算，`^` 是乘方。逐位运算采用目标数位；`dit_min` 与 `dit_max` 分别取每一位的较小、较大数字，`dit_add_mod` 与 `dit_sub_mod` 不进位、不借位。

```el
import { dit_min, dit_max, dit_add_mod, dit_sub_mod } from "el:number/dit-operations.el"

console.stdout.writeLine(dit_min(1, 0))           // 0
console.stdout.writeLine(dit_max(1, 0))           // 1
let mixed = dit_add_mod(1, 1)
console.stdout.writeLine(dit_sub_mod(mixed, 1))    // 1
```

- `~`、`&&`、`||` 及其重载声明都不是 EL 的运算符。
- `<<`、`>>` 可重载，但 Number 不提供移位；需要固定数位宽度时用 `DitInt` 或 `DitSet`。
- `Number` 使用目标基数。基数 2 时采用无限符号扩展；其他基数只接受非负整数，高位补零。固定二进制协议不改变基数，见[为什么 EL 没有异或](why-no-xor.md)。

## 常见易错点

| 想写 | 实际写法 |
| --- | --- |
| `a && b` | `a & b` |
| <code>a &#124;&#124; b</code> | <code>a &#124; b</code> |
| `cond ? x : y` | `if (cond) { x } else { y }` |
| `x ** 2` | `x ^ 2` |
| `~x` | 无通用位非；固定宽度可用全最大数码掩码逐位模减来翻转 |
| `f -1` | `f(-1)` |
| `a < b < c` | `a < b & b < c` |
| `"2" + 1` | `"2" + Text(1)` |

空格应用一次传入同一逻辑行的多个实参：`f g x + 1` 是 `f(g, x + 1)`，`f x.foo` 是 `f(x.foo)`。要先调用 `f(g)`，再调用得到的函数，就写 `f(g)(x)`。以一元 `-`、`+`、`!` 开头的实参必须写括号。逐元素运算写在 `batch` 块内；`.*`、`./`、`.^` 已删除。`a & b ^ c` 按幂优先分组为 `a & (b ^ c)`。

## 带走这三样

- `&`／`|` 是短路逻辑并返回原值；要布尔结果就让条件上下文判定。
- 没有 `&&`、`||`、`?:`、`**`；乘方是 `^`，逐位运算用 `dit_min` 等函数。
- 运算符按类型分派，重载能改求值与结果类型，改不了优先级和短路本身。

## 下一站：控制流

> `if` 也是表达式——那循环的值又是什么？

- 主推进：[控制流](control-flow.md)：把条件、循环和跳转都当成能产生值的东西来用。
- 想补类型基础：[值与类型](values.md)。
