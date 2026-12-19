# 控制流

## 条件表达式

`if condition { consequent } else { alternative }` 是表达式，值来自被选中块；省略 `else` 且条件为假时结果为 `nil`。条件外层括号可省略。多路分支使用 `match value { pattern => expression }`：只求值一次目标值，分支不会贯穿，也支持比较模式（如 `== expr`、`!= expr`、`=== expr`、`!== expr`）、`if expr` 守卫分支与构造器解构；未命中任何分支时抛出 `MatchError`（需要忽略其余情况时显式写 `_ => {}`）。`switch`、`case`、`default` 不再是控制流关键字（仅 `case` 在证明块内使用）。

`matches` 与 `notmatches` 用模式检查值并返回布尔值，但不引入载荷绑定。完整依值模式的 parser 支持仍需按实际实现验证。

## 控制头绑定

- `if let x = expression { ... }` 或 `if const x = expression { ... }`：只求值一次。结果不是 `nil` 时执行真分支并绑定 `x`；`f`、零和空文本仍是已有值。绑定在 `else` 与 `if` 之后不可见。
- `if (let x = initializer; condition) { ... } else { ... }`：先初始化一次，再判断条件。也可用 `const`，或用头部顶层换行替代分号。绑定在条件和两个分支中都可见，在整个 `if` 结束时清理。
- `match let x = expression { ... }` 或 `match const x = expression { ... }`：只求值一次，`x` 在各分支模式、守卫和分支体内可见。`nil` 也按普通目标值参与匹配。当前 ELC 的编译期条件导入不接受具名目标绑定。

以下写法先计算一次剩余库存，再用比较结果选分支。两个分支都能读取 `remaining`。

```el
let available = 3
let requested = 5
if (const remaining = available - requested; remaining >= 0) {
	console.stdout.writeLine("剩余 ", remaining)
} else {
	console.stdout.writeLine("缺少 ", -remaining)
}
```

输出为 `缺少 2`。

## 循环

| 形式 | 行为 |
|---|---|
| `while condition { body }` | 每轮开始前判断条件。 |
| `while let x = expression { body }` / `while const x = expression { body }` | 每轮求值一次；遇到 `nil` 结束，否则在本轮绑定 `x`。 |
| `do { body } while (condition)` | 执行循环体后判断，因此至少执行一次。 |
| `for (init; condition; step) body` | C 风格计数循环，括号必需。 |
| `for (let item in iterable) body` / `for (const item in iterable) body` | 遍历元素；此形式的头部括号可省略。`const` 禁止重绑本轮变量；结束由迭代器决定，而不是由元素是否为 `nil` 决定。 |

普通 `while` 的条件与循环体同一行时，写 `while (condition) body` 或 `while condition { body }`；也可以在条件后换行。

循环结果为最后执行语句的值；零次迭代为 `nil`。带标签的 `break` 和 `continue` 都只选择词法包含它们的循环。在 C 风格循环中，`continue` 先完成清理，再执行步进表达式并检查条件。

范围循环基于 `iterator(): Cursor` 与 `Cursor.next(): Step` 协议，每轮读取推进结果的 `done`。若为假，本轮读取 `value`，即使它是 `nil` 或 `f` 也照常执行循环体。若为真，或循环因 `break`、`return`、抛错、取消提前退出时，循环持有的隐藏游标离开作用域并执行其 `destructor()` 完成清理（不要求游标额外实现 `close()`），异步析构自动等待，异常按普通析构聚合规则处理。数组等可重复遍历的来源每次打开独立游标。单次读取的来源首次成功打开时就交出读取权，随后经原值或别名重新打开都会抛错。游标析构也不会归还读取权，迭代适配器保留这项约束。

## 局部标签与跨函数入口 {#labels-and-entries}

局部标签写作 `name: statement`。规范在直接所属块建立前向可见的同名常量。`goto` 按普通词法查找目标，局部标签值可暂存和传递，但跳转时必须证明目标属于当前调用且区域已建立。向前不得跨越初始化，向后跨过值声明时先清理离开的活值，重新执行声明会产生新的绑定实例。带标签的 `break` 和 `continue` 仍按词法包含关系选择控制声明。

标签值使用标准库类型 `label`。`const name: label` 是对后文同名标签的可选前置提示。带初始化器的 `const` 可以像普通值绑定一样保存目标。

`name :> statement` 使标签对同模块的其他函数可见，`export name :> statement` 还允许具名导入。同一次调用内，顺序经过与跳向该标签沿用局部标签规则。跨函数跳转时，编译器从目标的可达代码推导它实际读取的外部运行期绑定，在源位置查找对应的同名值，再退出源调用并清理。清理成功后从标签开始执行，结果直接交付原调用者。借用须在源调用退出后依然有效。

规范要求连续入口尾转移的控制栈空间与转移次数无关，覆盖直接、间接和跨 EL 模块转移。`goto` 指向局部循环标签时会重建循环，`continue` 则推进当前循环。

!!! note "实现状态"
    编译器源码已接入同一函数内的标签流转和一部分跨函数空载荷转移。带值跨函数转移、通用运行期标签值及端到端执行验收仍有缺口。

## 原生地址跳转 {#unsafe-goto}

`unsafe goto address` 求值一次 `ptr` 表达式，随后把 CPU 的下一条指令地址设为该值。跳转动作不调栈、不改返回地址、不执行 EL 清理或传递参数。地址有效性和目标所需的机器状态由代码作者保证。该操作需要支持原生地址跳转的后端，编译期执行不可用。

!!! note "实现状态"
    编译器源码已接入 x64 和 AArch64 原生后端及 LLVM x64 发射路径。端到端 EL 编译与执行仍待验收。

## 相关条目

- [表达式与运算符](expressions.md)
- [函数](functions.md)
- [语法标准](https://github.com/steve02081504/el/blob/master/docs/spec/12-syntax.md)
- [范围循环与迭代器](https://github.com/steve02081504/el/blob/master/docs/spec/17-range-loops-and-iterators.md)
- [局部标签、跨函数入口与尾转移规范](https://github.com/steve02081504/el/blob/master/docs/spec/reference-origins-and-control.md#受限制-goto-与统一标签)
