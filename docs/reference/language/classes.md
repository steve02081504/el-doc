# 类、对象与生命周期

| 查询 | 规则 |
| --- | --- |
| 赋值模式 | 具名用户类必须选择 `copy`、`shared` 或 `unique` |
| 构造转换 | 默认显式；合格的 `implicit constructor` 可隐式参与 |
| 析构 | 默认 `aggressive`，也可选择 `statement` 或 `scope` |
| 共享 | 引用同一对象，不提供并发同步 |

## 类声明

```el
@assign(mode: "copy")
class Point {
	let x = 0
	constructor(x: Number) {
		init this
		this.x = x
	}
}
```

用户类型必须明确选择 `@assign(mode: "copy")`、`@assign(mode: "shared")` 或 `@assign(mode: "unique")`，没有默认赋值模式。`assign` 和 `destruct` 已由默认环境提供，通常无需显式导入。类可声明字段、方法、构造器、析构器、运算符以及不变量 `invariant { expr }`。继承用 `extends`，接口使用结构匹配；`implements` 可声明完整契约断言。普通字段在构造时确定类型，动态类则通过 `@dynamic` 采用专门的动态字段操作。将 `@assign(mode: "copy")` 派生类通过按值赋值向上转换为 `@assign(mode: "shared")` 基类属于未定义行为（`elf` 报错）；需通过 `ref` 或 `borrow` 取得该基类视图，且不得从中逃逸出独立的 `@shared` 句柄。

## 构造与分派

具名类通过调用类名构造实例。空体或仅含 `super` 调用的构造器可省略 `init this`；包含其他语句且未委托 `init this(...)` 时，须显式写 `init this`（省略会触发 `elf` 警告）。构造器默认只参与显式构造；`implicit constructor` 可成为符合规则的隐式目标转换候选。虚方法显式标记 `virtual`，覆盖必须写 `override`。运算符重载可在类内或满足关联规则的类外声明。

## 动态字段 {#dynamic-fields}

`@dynamic` 实例的公开成员先查实例动态表，再查类声明。命中动态字段时，即使值为 `nil` 也停止查找。两处都找不到时，普通读取返回内置空值。私有成员直接按声明访问。

| 操作 | 默认行为 |
| --- | --- |
| `let bag.label = nil` | 创建动态字段，推断类型为 `nil_t`。动态表已有该键时重复创建报错，同名类声明不妨碍创建 |
| `bag.label = value` | 更新动态字段，未命中则按声明成员的规则写入。两处都没有时报错 |
| `bag?.label = value` | 受保护的写入位置缺失时返回 `nil`，跳过右侧。已有位置存着 `nil` 时仍可写 |
| `del bag.label` | 删除动态条目返回 `t`，没有条目返回 `f`。同名声明成员重新可见 |

要同时容纳文本和空值，创建时写 `let bag.label: Text | nil_t = nil`。删除后可以重新声明并重新推断类型。对照示例见[包裹标签](../../language/classes.md#bag-label)。

默认文本下标与公开点成员采用相同的查找顺序。`let bag[key] = value` 与 `del bag[key]` 分别分派，均不经过 `operator[]`。`del this.label` 操作成员，`del this` 则按[词法绑定规则](declarations.md#del-binding)移除当前接收者名字。

## 析构与清理

带完整代码和输出的对照见[激进生命周期与析构时机](aggressive-lifetimes.md)。默认策略允许对象在作用域内部就结束生命；`scope` 才要求至少等到名称作用域末尾。

类声明通过 `@destruct(mode: ...)` 选择 `aggressive`、`statement` 或 `scope`，强度顺序为 `aggressive < statement < scope`。未声明时默认采用 `aggressive`，有基类时则继承全部直接基类中的最强策略作为下界；派生类不能把继承来的策略改弱，否则编译报错。析构失败、异步清理及构造失败时的部分对象清理由生命周期合同规定；控制转移也必须履行清理义务。

赋值模式属性是必需的。经 const 访问路径的写入受限，但不会冻结所有别名。构造失败后的部分初始化清理有独立规则。

## 相关条目

- [类型转换](conversions.md)
- [生命周期、借用与清理](lifetimes.md)

- [类型](types.md)
- [声明与绑定](declarations.md)
- [对象与类型规范](https://github.com/steve02081504/el/blob/master/docs/spec/05-objects-and-types.md)
- [函数与生命周期规范](https://github.com/steve02081504/el/blob/master/docs/spec/06-functions-and-lifetimes.md)
- [语法标准](https://github.com/steve02081504/el/blob/master/docs/spec/12-syntax.md)
