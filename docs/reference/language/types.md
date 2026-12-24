# 类型

| 查询 | 规则 |
| --- | --- |
| 局部注解 | `let` 注解是值版本的上界 |
| 联合 | `T | U` 表示类型联合 |
| 普通隐式转换 | 每条路径最多一层用户隐式转换 |
| 缺失 | `nil` 与 `f` 不同，条件中缺失按假处理 |

## 类型表达式

类型注解写作 `name: Type`。类型语法包括函数类型、泛型实参、联合类型、元组与类型查询。泛型实参通常必须写出形参名；仅当实参列表恰有一个参数且声明的首个形参是类型参数时，允许省略名称，例如 `Array<ExamplePoint>`。

```el
// @external origin: ExamplePoint, ExamplePoint: type
let point: ExamplePoint = origin
let maybeText: Text | nil_t = nil
```

这里仅展示注解写法。类型位置的 `|` 表示联合类型；表达式中的同一符号按表达式上下文解释。

类型参数与值参数的声明、具名实参、单类型参数简写及 `@requires` 候选约束见[泛型与约束](generics.md)。

### 用 `via` 指定实现 { #via }

`T via Impl` 为类型 `T` 指定实现。后缀从左向右结合，`(T via Impl)[]` 指定元素的实现，`T[] via ArrayImpl` 指定整个数组的实现。

例如，`Sample[] via SoA<Sample>` 把同一字段的值存放在同一列。仍然可以按下标读取记录，也可以通过 `.columns` 访问列视图。示例见 [SoA](../../stdlib/api/modules/collections/representations/soa.md)。

`via` 只在类型后缀位置有这个含义，仍可用作变量名或成员名。

## 声明约束与当前位置的类型

每次初始化或写入都建立一个值版本。读取、`typeof` 和重载选择使用当前位置可到达的类型。显式注解规定绑定可以接收哪些值。省略注解的局部 `let` 可以在后续写入时换类型。分支合流需要容纳所有可达版本。

在 `let x: Base = Derived()` 中，能无歧义地适配到 `Base` 的派生值保留 `Derived` 类型。后续可给 `x` 写入其他满足 `Base` 的值。若初值不属于 `Base` 且 `Base` 指定具体类，初始化按显式 `Base(expr)` 处理，shared 类也适用。

<a id="numeric-range-updates"></a>
### 数值范围如何随写入变化

```el
let Minute: type = Natural where { it <= 60 }
fn shift(input: Minute) {
	let total: Number = 3
	total = total + input
	return total
}
```

| 位置 | 可推导的范围 |
| --- | --- |
| `total` 初始化后 | 单个整数 3 |
| 函数入口的 `input` | 0 到 60 的整数，含两端 |
| 加法写回后的 `total` | 3 到 63 的整数，含两端 |

把两个下界相加得到 3，把两个上界相加得到 63。`total` 的声明允许写入普通数值，所以 63 可以写回。若把同一个结果写入 `Minute` 位置，还须检查它是否超过 60。范围描述当前值的可能性，精化条件限制目标能接收的值。

精确算术、近似区间与显式环绕的选择见[数值与位类型](../../language/numeric-types.md)。这里描述规范合同，未验证编译器对本例的范围推导。

<a id="container-construction-inference"></a>
### 容器的构造推断

数组、Map 和 Set 的构造推断由容器库登记。函数内声明在同一函数内求解，模块声明在同一模块内求解，类声明在同一类内求解。证据不足或无法确定唯一类型时，在声明处报错。

空数组可由范围内的用法提供元素类型。`let xs = @[Derived()]` 也可由同一范围内需要 `Base[]` 的调用推断出更宽的元素类型。`let xs: Base[] = @[Derived()]` 则已给出约束，后续使用须满足它。

!!! note "实现状态"
    seed 支持部分函数局部数组推断。统一的容器登记及模块、类内推断仍待接通。

## 值集合与文本键签名

以下为设计中的类型工具。值域可以表达单点、区间、前缀以及它们的并、交、差。遍历 `"ab"` 追加 `'c'` 的结果时，元素域包含 `'a'`、`'b'`、`'c'`，因此只接受前两个字符的函数无法接收该迭代元素。数组 `@[0, 3]` 加入一个 `[2, 50]` 的整数后，元素域为 `{0} ∪ [2, 50]`。这个域排除 1，但仍包含 21 到 50。

索引运算符可以用文本键域描述读取签名。例如把 `On` 前缀域减去 `On_` 前缀域，再用该域作为 `operator[]` 的参数类型。这样 `handlers["OnClick"]` 可以按签名返回函数，`handlers["On_Click"]` 会在键检查时被拒绝。普通 `Text` 键可以先做受检窄化，再用于索引。

若同时声明接收 `On`、`On_` 两种前缀的重载，已知以 `On_` 开头的键选较窄的重载。静态类型只保证 `On` 的键选覆盖整个域的重载。需要按实际键分派时，先检查前缀再在分支中调用。运行时取得的前缀可用于匹配和分派，类型实参所需的域在编译期确定。

## 联合与动态类型

`any` 表示动态类型存储。`t_t`、`f_t`、`nil_t` 是标准环境提供的普通类型，不是编译器内建类。`f` 与 `nil` 是不同的值；缺失结果与假值不同，但条件中缺失按假值处理。

`Bool` 是 `t_t | f_t` 的类型别名，布尔值本来就是这两种类型之一，不需要再转换成该联合。不要把值名字 `t`、`f` 与类型名字混写成 `t | f`。`Bool(value)` 是同名的条件求值函数，按输入返回 `t` 或 `f`；相关例子见[条件转换](conversions.md#conditions)。

## 相关条目

- [左值、右值与亡值](value-categories.md)
- [赋值、复制与共享](assignment-semantics.md)
- [复制消除](copy-elision.md)

- [类型转换](conversions.md)
- [重载解析](overload-resolution.md)

- [声明与绑定](declarations.md)
- [表达式与运算符](expressions.md)
- [语法标准](https://github.com/steve02081504/el/blob/master/docs/spec/12-syntax.md)
- [核心语义](https://github.com/steve02081504/el/blob/master/docs/spec/03-core-semantics.md)
- [数值语义](https://github.com/steve02081504/el/blob/master/docs/spec/04-numbers.md)
