# 类、对象与生命周期

| 查询 | 规则 |
| --- | --- |
| 赋值模式 | 具名用户类必须选择 copy 或 shared |
| 构造转换 | 默认显式；合格的 `implicit constructor` 可隐式参与 |
| 析构 | 默认 `aggressive`，也可选择 `statement` 或 `scope` |
| 共享 | 引用同一对象，不提供并发同步 |

## 类声明

```el
@assign(mode: "copy")
class Point {
	let x = 0
	constructor(x: Number) { this.x = x }
}
```

用户类型必须明确选择 `@assign(mode: "copy")` 或 `@assign(mode: "shared")`，没有默认赋值模式。`assign` 和 `destruct` 已由默认环境提供，通常无需显式导入。类可声明字段、方法、构造器、析构器和运算符。继承用 `extends`，接口使用结构匹配；`implements` 可声明完整契约断言。普通字段在构造时确定类型，动态类则通过 `@dynamic` 采用专门的动态字段操作。

## 构造与分派

具名类通过调用类名构造实例。构造器默认只参与显式构造；`implicit constructor` 可成为符合规则的隐式目标转换候选。虚方法显式标记 `virtual`，覆盖必须写 `override`。运算符重载可在类内或满足关联规则的类外声明。

## 动态字段

在默认动态存储中，用 `new record.extra = value` 创建字段，用普通赋值更新已经存在的字段。字段类型可在创建时显式声明，也可由初值推断。写入 `nil` 清除运行期字段，普通读取已清除的字段会抛错。带 `nil` 初值创建缺失字段会保持缺失，目标已存在时仍报告重复创建。类声明中的固定字段继续按各自的类型处理赋值。

`delete record.extra` 返回字段是否被移除。默认删除与写入 `nil` 都会使该字段的存储借用失效。命名 setter 和下标重载按普通规则分派，写入 `nil` 时会收到该值。自定义 `new`、`delete` 由各自的重载处理。

## 析构与清理

带完整代码和输出的对照见[激进生命周期与析构时机](aggressive-lifetimes.md)。默认策略允许对象在作用域内部就结束生命；`scope` 才要求至少等到名称作用域末尾。

类声明通过 `@destruct(mode: ...)` 选择 `aggressive`、`statement` 或 `scope`。默认使用 `aggressive`。实际具体类自己的设置决定策略。析构失败、异步清理及构造失败时的部分对象清理由生命周期合同规定；控制转移也必须履行清理义务。

赋值模式属性是必需的。经 const 访问路径的写入受限，但不会冻结所有别名。构造失败后的部分初始化清理有独立规则。

## 相关条目

- [类型转换](conversions.md)
- [生命周期、借用与清理](lifetimes.md)

- [类型](types.md)
- [声明与绑定](declarations.md)
- [对象与类型规范](https://github.com/steve02081504/el/blob/master/docs/spec/05-objects-and-types.md)
- [函数与生命周期规范](https://github.com/steve02081504/el/blob/master/docs/spec/06-functions-and-lifetimes.md)
- [语法标准](https://github.com/steve02081504/el/blob/master/docs/spec/12-syntax.md)
