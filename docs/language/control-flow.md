# 控制流

> `if`、块、循环都产生值。认出这一点，很多“先声明一个变量、再到处赋值”的写法就没有必要了。

!!! abstract "🎯 读完这页，你能"
    - 把 `if` 的值直接当初始化器、实参、箭头体返回值或 `return` 操作数用
    - 在 `while`、C 风格 `for`、范围循环之间选对那一个
    - 用 `match` 和带标签的 `break`／`continue` 把嵌套拉平
    - 写出局部跳转、跨函数入口和通过变量选目标的 `goto`

    <span class="el-chip">⏱ 约 15 分钟</span> <span class="el-chip">前置：[运算符与表达式](operators.md)</span>

## 一句话结论

==EL 没有“语句不产生值”这回事：分支、循环、块都产生值；但普通块体函数必须显式写 `return`（或改用箭头体 `=>`）才会返回值。==

## `if` 是表达式，值从被选中的分支来

给借阅记录生成状态文字，方便打印提醒。读完时标为“可以还书”，否则标为“继续阅读”。

```el
let pagesRead = 72
let totalPages = 100
let status = if (pagesRead >= totalPages) { "可以还书" } else { "继续阅读" }

console.stdout.writeLine(status)   // 继续阅读
```

- 每个分支是一个块，块的值就是它最后执行语句的值；`if` 的值取被选中分支的值。
- 没有 `else` 且条件为假时，结果是 `nil`：

```el
// @external pagesRead: Number, totalPages: Number
let reminder = if (pagesRead >= totalPages) { "请在周五前归还" }
console.log.value(reminder)   // nil：尚未读完，这次没有生成归还提醒
```

- 条件不需要外层括号，圆括号只用于表达式分组：

```el
// @external pagesRead: Number, totalPages: Number
if pagesRead >= totalPages {
	console.stdout.writeLine("请带上这本书")
}
```

- 不写外层括号时，条件到行末结束，下一条语句就是分支；同一行也可以用 `{` 或 `return` 等控制流起始项标出分支。例如 `if canBorrow book return book` 的条件是 `canBorrow(book)`，分支是 `return book`。函数有几个参数不改变条件与分支的边界。
- `else` 结合最近的、尚未匹配的 `if`，嵌套时按这个规则读，不要靠缩进猜。
- `if` 的值可以直接作为初始化器、实参、`return` 的操作数或箭头函数体（`=>`）的返回值，不要求先赋给变量。

!!! example "动手 30 秒"
    把 `pagesRead` 改成 `100` 再跑，第一个输出变成“可以还书”。改成 `99`，应仍为“继续阅读”。先预测，后核对。

## 循环也返回最后那条语句的值

```el
let saved = 0
while (saved < 30) {
	saved += 10
	console.stdout.writeLine("已攒：", saved, " 元")
}

let attempts = 0
do {
	attempts += 1
} while (attempts < 2)
```

第一段依次显示已攒 10、20、30 元：每轮存入 10 元，到达目标后停止。下面的 `do while` 片段用来对比执行顺序，最终 `attempts` 是 `2`。

- `while` 的条件同样可以省略外层括号；`do while` 的尾部条件要求括号。
- `do while` 先执行一次循环体再检查条件，所以循环体至少执行一次。
- 两个循环的值都按“最后执行语句的值”规则；零次迭代时值是 `nil`。

## 需要计数器时：C 风格 `for`

```el
for (let i = 0; i < 3; i += 1) {
	console.stdout.writeLine(i)   // 0 1 2
}

let sum = 0
for (let i = 1; i <= 10; i += 1) {
	sum += i
}
console.stdout.writeLine(sum)   // 55
```

- 三段式必须带括号，形式是 `for (init; cond; step) statement`。
- `init` 里声明的 `let` 只在循环内可见；省略 `cond` 视为 `t`。
- `continue` 先执行 `step` 再判断条件；`break` 跳过 `step`。
- 零次执行时循环的值是 `nil`，`break`／`continue` 保留此前最后产生的语句值。

!!! warning "常见坑：`in` 形式能省括号，三段式不能"
    **现象。** 写惯了 `for (let name in names)`，改成 `for let i = 0; i < 3; i += 1` 就报语法错误。**原因。** 只有带 `in` 的头部可以省略括号。**改法。** 三段式一律写 `for (...)`，别跟 `in` 形式混。

## 迭代用范围循环

```el
let reminders = @["带水杯", "还图书", "整理书包"]

for (let reminder in reminders) {
	console.stdout.writeLine("明日提醒：", reminder)
}

for (let day in 1..4) {
	console.stdout.writeLine("第 ", day, " 天读 10 页") // 第 1、2、3 天
}
for (let day in 1..|4) {
	console.stdout.writeLine("第 ", day, " 天读 10 页") // 第 1、2、3、4 天
}

for in reminders {
	console.stdout.writeLine("明日提醒：", it) // 省略变量：it 指代当前提醒
}
```

- 带 `in` 的头部括号可省略；省略元素变量时写 `for in c` 或直接 `for c`，循环体用 `it` 指代元素。
- 只需要重复 50 次时，写 `for ..50 { ... }`。需要用下标时，写 `for let index in ..50 { ... }`，依次取 0 到 49。区间的端点只求值一次。
- 同一个 `for` 内不能混写三段式与范围循环的片段；三段式必须带括号。
- 循环自动等待迭代结果、结束信号和清理，没有单独的 `for await` 语法。
- 元素按元素类型的复制／共享协议交给循环体：共享类型元素改字段会反映到容器；整体重绑元素变量不会写回容器槽位。

## `match` 不贯穿，分支用 `=>` 分隔

```el
let command = "start"

match command {
	"start" => console.stdout.writeLine("starting")
	"stop" => console.stdout.writeLine("stopping")
	_ => console.stdout.writeLine("unknown")
}
```

??? question "先猜：在 `match` 的某个分支里写 `break`，会跳出 `match` 吗？"
    不会。`match` 分支执行完直接离开，不需要 `break`；写在这里的 `break` 作用于外围循环，没有外围循环时直接报错。这是从 C 系语言带过来的最贵的一个习惯。

- 目标值只求值一次；各分支按顺序匹配，只求值实际检查到的模式或守卫。
- 不贯穿：分支执行完直接离开 `match`。
- 分支用 `=>` 分隔，不用冒号；支持字面量、比较模式（如 `== expr`）、构造器解构和 `if` 守卫分支。
- `match` 是表达式，结果取被选中分支的值；若没有任何分支命中则抛出 `MatchError`，需要兜底忽略时显式写 `_ => {}`。`switch`、`case`、`default` 已不再作为控制流关键字。

可以用 `match let` / `match const` 给目标值命名并在守卫里使用：

```el
let isReady = (state: Text) => state == "ready"
let command = "ready"

match const state = command {
	if isReady(state) => console.stdout.writeLine("ready")
	_ => console.stdout.writeLine("wait")
}
```

## 带标签的 `break`／`continue`：少一层嵌套

```el
outer: for (let i in 0..3) {
	for (let j in 0..3) {
		if (j == 1) continue outer
		if (i == 2) break outer
		console.stdout.writeLine(i, "-", j)
	}
}
```

输出是 `0-0` 与 `1-0`，第三轮在 `j == 0` 时被 `break outer` 结束。

- 标签写作 `name: statement`，可以标在循环上，也可以标在显式块上；标在普通语句上时只提供一个跳转入口。
- `break name` 结束目标循环或目标块，`continue name` 只对循环成立，结束目标循环的当前轮。
- 带标签的 `break`／`continue` 按词法包含关系选择控制声明；同一块内不能重复声明标签。
- 不带标签的 `break`／`continue` 作用于最近的适用循环。

## 局部 `goto` 可以重试一段区域或一次跳出多层

多数情况用 `break` 和 `continue` 就够了，`goto` 留给两类场景：重试一段已经建好的区域，以及从多层嵌套里一次跳到收尾。它是结构化的、受检查的跳转，不是可以指向任意地址的汇编跳转。

标签写作 `name: statement`；空的落点写 `done: ;`。标在显式块上的标签同时提供入口与 `break` 出口，标在循环上的标签还多一个 `continue` 继续边。`goto` 只能选中入口，不能当 `continue` 用。

```el
let attempts = 0
retry: {
	attempts += 1
	if (attempts < 3) goto retry
	console.stdout.writeLine("ready after ", attempts)
}
```

`goto retry` 跳到块入口：离开当前区域时先执行该区域的 `finally`、局部变量与临时值清理，清理成功后才落到入口。块被重新建立，`attempts` 声明在块外，所以状态保留，第三次进入时才打印 `ready after 3`。

向前跳同样合法，常用来跳出多层嵌套：

```el
let words = @["alpha", "", "beta"]
let found = ""
scan: for (let word in words) {
	if (word == "") break scan
	if (word == "beta") goto done
	found = word
}
done: ;
console.stdout.writeLine(found)
```

`done: ;` 是块内的空语句，只作为落点；`goto done` 先结束 `for` 的游标和本轮局部状态，再继续执行标签后面的语句，所以不会跳过 `found` 的声明或它的清理义务。

局部 `goto` 遵守同一次函数调用的边界：

- 只能在同一函数、同一次 activation 内跳转，不能跨 lambda、任务、ABI 边界或续行。
- 不能从外部跳进嵌套块、`try`／`catch`／`finally` 或循环体内部，也不能跳过局部声明去使用尚未建立的变量。
- 跳到整个块或整个循环的入口是合法的，那会重新建立该区域；跳进循环体内部则不合法。
- 跳往循环标签会关闭旧游标并从入口重建循环，不执行 `continue` 的步进，也不保证旧 `for` 的 step 语义。
- 离开区域时先完成清理，清理失败会代替这次跳转；异步清理要等待完成。

可以跳到 `block` 或 `while` 这一级的入口，因为入口正是区域开始建立的地方；但不能越过入口直接落到循环体中间的某条语句，那里的局部状态还没有建立。这条规则和“所有语句都有值”是同一套清理模型的两面：跳转不能制造一个清理责任说不清的状态。

`goto` 也不替代 `continue`。需要“进入下一轮但保留循环状态”时写 `continue`；需要“把整个循环从初始化重新走一遍”时才写 `goto` 到循环标签。

`break name` 也可以提前结束一个带标签的块，这在参数校验里比多层 `if` 更平：

```el
let path = "src/main.el"
check: {
	if (path == "") break check
	if (!path.endsWith(".el")) break check
	console.stdout.writeLine("compiling ", path)
}
console.stdout.writeLine("done")
```

`break check` 只离开 `check` 块，不会影响外层循环；块结束后的语句照常执行。块本身没有“失败原因”载荷，需要区分成功与提前退出时，把状态写在块外的变量里。

## 用 `:>` 跳进另一个函数的入口

下面把原价和优惠金额交给结算入口。

!!! note "工具链状态"
    下方输出是规范预期。目前原生后端只接入部分无需交付值的跨函数跳转。这个例子需要交付 `price` 和 `discount`，仍待接入。

```el
fn checkout(price: Number, discount: Number): Number {
	charge :> return price - discount
}

fn memberCheckout(price: Number): Number {
	let discount = 5
	goto charge
}

console.stdout.writeLine(memberCheckout(20))
```

预期输出为 `15`。`charge :>` 让同模块的其他函数也能看到这个标签。`goto charge` 从跳转处取出 `price` 和 `discount`，因为目标执行 `return price - discount` 时会读到这两个标签外的局部变量。跳转先完成 `memberCheckout` 的清理，随后从 `charge` 执行，将结果直接交给原调用者。

??? question "先猜：把 `discount` 改名为 `coupon`，还是会扣 5 吗？"
    跳转会因缺少 `discount` 而报错。即使 `coupon` 的值和类型相同，目标代码仍读的是 `discount`。

普通调用 `checkout(20, 5)` 顺序走到 `charge` 时，仍在本次调用中用已有的 `price` 和 `discount` 执行 `return`。如果给 `checkout` 加一个目标代码从未读取的参数，`memberCheckout` 无须提供同名变量。

`:>` 也用于模块顶层的标签。用 `:` 声明的顶层标签只在顶层可见，同一个模块里的函数也需要 `:>` 才能引用它。找到标签后，跳转仍须满足目标区域的进入规则。

## 把标签存进变量，再用 `goto` 跳过去

把上例中 `memberCheckout` 的 `goto charge` 换成两行 `let next = charge` 和 `goto next`，其余代码照旧。预期仍输出 `15`。赋值保存目标标签，`price` 和 `discount` 到执行 `goto next` 时才按名取得。

局部标签也可以保存。下面的 `approved` 在当前函数调用中标记收尾位置，变量 `next` 保存这个位置。

```el
fn review(ready: Bool): Text {
	let next = approved
	if (ready) goto next
	return "等待复核"
	approved: ;
	return "通过"
}

console.stdout.writeLine(review(t))
console.stdout.writeLine(review(f))
```

预期依次输出 `通过` 和 `等待复核`。标签在所属块内允许先引用后声明。通过变量跳向局部标签时，每个可能的落点都必须属于当前这一次函数调用，且目标区域已建立。带标签的 `break`／`continue` 依然使用词法上包住它们的控制声明。

标签值的类型是标准库 `label`。可以在 `let next = approved` 前写一行 `const approved: label`，提示读者往下找同名的 `approved:`。这行可由 `elf --write` 补写，省略它时先引用标签仍然合法。目前编译器只处理能证明始终指向同一个落点、且只用于跳转或复制目标的变量。

!!! example "动手 30 秒"
    在结算示例的 `let next = charge` 与 `goto next` 之间加一行 `discount = 8`。预期输出变为 `12`，可以用它核对入口输入的取值时机。

## 用 `export` 让另一个模块跳到入口

把结算规则放进 `billing.el`。`export` 写在入口名之前，只导出 `charge`。外层函数 `checkout` 仍属于 `billing.el` 的私有绑定。

```el
fn checkout(price: Number, discount: Number): Number {
	export charge :> return price - discount
}
```

在同一目录保存 `order.el`，用具名导入给入口取一个本地名字 `chargeOrder`。

```el
import { charge as chargeOrder } from "file:./billing.el"

fn totalForOrder(price: Number): Number {
	let discount = 3
	goto chargeOrder
}

console.stdout.writeLine(totalForOrder(20))
```

运行 `el run order.el`，规范预期输出 `17`。`goto chargeOrder` 在 `totalForOrder` 中取 `price` 和 `discount`，再进入 `billing.el` 的 `charge`。导入别名只给标签换名，目标代码仍读取 `price` 和 `discount`。

??? question "先猜：去掉 `export` 后，`order.el` 还能找到 `charge` 吗？"
    `charge` 会成为 `billing.el` 的私有入口，`order.el` 的具名导入将报错。

相关规则见[局部标签与跨函数入口](../reference/language/control-flow.md#labels-and-entries)和[模块与包](modules.md)。

## `unsafe goto` 直接设置下一条指令的地址

下面的片段展示如何使用调用者已经准备好的原生代码地址。`ptr` 是原生地址类型。

```el
fn jumpTo(address: ptr) {
	unsafe goto address
}
```

求得地址后，CPU 从该地址执行，原有栈帧和返回地址保持原样。这个跳转不执行 `finally`、析构、参数传递或 ABI 调整。因此，即使 `address` 是一个函数的地址，也只有当前机器状态已经满足目标代码的要求时才能跳过去。无效地址或不匹配的机器状态会产生未定义行为。

??? question "先猜：跳走前会执行当前的 `finally` 吗？"
    不会。`unsafe goto` 的跳转动作只修改下一条指令的地址。普通 `goto` 才会按 EL 的作用域和清理规则跳转。

本例用于说明底层语义。原生后端支持状态见[控制流参考](../reference/language/control-flow.md#unsafe-goto)。

## 函数返回值：块体要写 `return`，箭头体直接返回

```el
fn sumTo(limit: Number) {
	let total = 0
	for (let i in 1..|limit) {
		total += i
	}
	return total
}

fn describe(value: Number) => if (value < 0) "negative"
	else if (value == 0) "zero"
	else "positive"

console.stdout.writeLine(sumTo(4))       // 10
console.stdout.writeLine(describe(-5))   // negative
```

- **块体 `{ ... }` 不会隐式返回最后一句**：普通具名函数、匿名函数和方法的非箭头体正常走到末尾时等价于裸 `return`，返回内置无结果值（`nil`）。想返回值就显式写 `return`，或者改用箭头体 `=>`（`fn b() => { 1 }` 等价于 `fn b() { return { 1 } }`，返回 `1`；而 `fn a() { 1 }` 返回 `nil`）。
- 块表达式、分支和循环自身依然产生值：块取最后执行语句的值，循环零次执行时值是 `nil`，`break`／`continue` 保留此前最后产生的语句值。
- 空函数体、空块、块体末尾和裸 `return` 都产生内置无结果值。显式 `return nil` 会查找名字 `nil`，有同名局部时返回那个局部的值。
- `return`、`throw` 这类不继续的控制转移类型为 `Never`，不产生可读取的占位值，分支类型合并时忽略它们。

```el
fn doNothing(): nil_t {
	return nil
}

console.log.value(doNothing())   // nil
```

## 完整例子：FizzBuzz

```el
fn fizzbuzz(n: Number) => if (n % 15 == 0) "FizzBuzz"
	else if (n % 5 == 0) "Buzz"
	else if (n % 3 == 0) "Fizz"
	else Text(n)

for (let n in 1..|15) {
	console.stdout.writeLine(fizzbuzz(n))
}
```

```text
1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
```

## 完整例子：查找

```el
let words = @["alpha", "beta", "gamma"]
let found: Text | nil_t = nil

for (let word in words) {
	if (word == "beta") {
		found = word
		break
	}
}

if (found is Text) {
	console.stdout.writeLine(found)       // beta
} else {
	console.stdout.writeLine("not found")
}
```

`found` 被声明为 `Text | nil_t`，循环外仍然保留这个类型；`is` 判断让你在分支里安全使用它，不需要先塞一个假字符串当“没找到”。

## 带走这三样

- `if`、块、循环都产生值；但普通块体函数走到末尾只返回 `nil`，需要返回值时写显式 `return` 或改用箭头体 `=>`。
- `match` 不贯穿、分支用 `=>`，未命中时抛 `MatchError`；在里面写 `break` 是错误习惯，它管的是外围循环。
- 用 `:` 标记当前调用中的落点，用 `:>` 声明跨函数入口。两种目标都能存进变量供 `goto` 使用。

## 下一站：函数与闭包

> 普通 `return` 只退出当前函数，那 `return 值 from 外层函数` 又是干什么的？

- 主推进：[函数与闭包](functions.md)：把控制流封进可复用的块，并读懂定向返回与闭包捕获。
- 想补条件里用到的运算符：[运算符与表达式](operators.md)。
