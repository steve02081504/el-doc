# 声明与绑定

## 变量绑定

| 声明 | 合同 |
|---|---|
| `let count = 0` | 可写绑定，可赋新值；无注解时值版本可改变类型。 |
| `let count: Number = 0` | 注解是上界；局部值版本可在上界内细化或加宽，不能越界赋值。 |
| `const limit = 10` | 不可重绑，必须初始化；违规写入属于未定义行为。 |
| `lazy let value = expression` | 运行期首次读取时初始化一次，不表示编译期求值。 |

内层作用域可以遮蔽外层名字。局部 `let` 的上界内流敏感细化不推广到函数参数、字段或容器元素注解。

## `del` 之后名字指向哪里 {#del-binding}

`del x` 在当前执行路径上移除名字与当前绑定的联系，成功返回 `t`。它不读取原值，不触发惰性初始化，也不强制析构。只读名字也可以删除。赋值为 `nil` 则保留绑定，仍会遮蔽外层名字。

```el
let price = 12
let oldPrice = () => price
price = 15
del price
let price = 20
console.stdout.writeLine(oldPrice())
console.stdout.writeLine(price)
```

预期依次输出 `15` 和 `20`。闭包在创建时选定绑定，所以能看到第一次修改。重新声明创建了另一个绑定，旧闭包继续读取原来的价格。

- **条件删除。** 若只在一个分支中执行 `del price`，该分支之后向外查找同名绑定，另一分支仍用原绑定。任一可达路径找不到名字时，后续使用处报编译错误。写入还要求每条路径选中的绑定都可写。
- **重新声明。** 到达新声明的所有路径都已删除原同域绑定时，允许重新声明。否则普通 `let` 重名由 ELF 报错，涉及 `const` 的重名由编译器拒绝。
- **删除范围。** 删除形参不会删除调用方的变量，删除循环变量不会删除容器元素。[导入名](modules.md#delete-import)和[动态字段](classes.md#dynamic-fields)也有各自的作用范围。

## 用 `capture` 公开原绑定 {#capture}

标准库宏 `capture` 把绑定包装成属性。下面的价签保留打印时的数字，柜台显示当前价格。

| 按顺序执行 | 结果 |
| --- | --- |
| `let price: Number = 12` | 建立可写的价格绑定 |
| `let ticket = @{ price: price }` | 普通对象当场读出数字，`ticket.price` 为 `12` |
| `let counter = capture @{ current: price, const display: price }` | 两个属性都指向原绑定，只有 `current` 可以写入 |
| `counter.current = 15` | `price` 和 `counter.display` 都变为 `15`，`ticket.price` 仍为 `12` |

`const display` 只限制通过这个属性写入。以后删除并重新声明 `price` 也不会改变两个属性的目标。

`capture @{ price }` 是同名简写。冒号右侧只接受单个绑定名，公开名不能重复。原绑定只读时只生成读取器。显式注解的绑定保留类型，未注解的可变绑定由当前库公开为 `any`，使用具体类型的运算前需先缩窄。

## 解构、属性与导出

对象和数组解构从源表达式中按从左到右的顺序初始化独立绑定，源表达式只求值一次。语法支持重命名、默认值、剩余项、嵌套和数组跳项；各值遵循其类型的复制或共享协议。

默认值的触发条件、剩余容器与来源的关系，以及循环中的用法见[解构绑定](destructuring.md)。

属性写在声明之前，使用 `@name(...)`，其参数形状由固定属性协议定义。`export` 使顶层声明可被其他模块导入；`export lazy let` 导出运行期惰性绑定。

`const` 限制经该绑定访问的写操作，不等于对所有别名做全局深冻结。`lazy` 是运行期绑定初始化机制，不会免除初始化异常或模块语义。

## 相关条目

- [绑定删除与闭包](https://github.com/steve02081504/el/blob/master/docs/spec/03-core-semantics.md#del-binding)
- [活绑定对象宏](https://github.com/steve02081504/el/blob/master/docs/spec/capture-bindings.md)
- [类型](types.md)
- [函数](functions.md)
- [语法标准](https://github.com/steve02081504/el/blob/master/docs/spec/12-syntax.md)
- [核心语义](https://github.com/steve02081504/el/blob/master/docs/spec/03-core-semantics.md)
- [惰性绑定与导入](https://github.com/steve02081504/el/blob/master/docs/spec/deferred-bindings-and-imports.md)
