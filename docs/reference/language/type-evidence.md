# 能力参数与关联类型

`given` 标记允许调用者省略的参数。函数体通过它调用实际操作，例如让调用者决定两个数按什么顺序排列。要在编译期筛掉不合适的类型，见[泛型与约束](generics.md)中的 `@requires`。

## 显式指定与逐层转发

```el
interface Order {
	fn compare(a: Number, b: Number): Number
}

@assign(mode: "shared") class Ascending {
	fn compare(a: Number, b: Number): Number { return a - b }
}

fn first(given order: Order, a: Number, b: Number): Number {
	if (order.compare(a, b) <= 0) { return a }
	return b
}

fn choose(given order: Order, a: Number, b: Number): Number {
	return first(a, b)
}

console.stdout.writeLine(choose(7, 3, order: Ascending()))
```

按这里的比较规则，预期输出为 `3`。外层调用用具名实参传入升序比较器。内层调用省略了 `order`，两个位置实参依次对应 `a`、`b`。编译器能从 `choose` 的参数中找到唯一的 `Order`，因此把同一个比较器传给 `first`。

如果把 `choose` 的参数改成普通的 `order: Order`，内层就要写 `first(a, b, order: order)` 才能保证沿用它。普通局部变量即使同名同类型，也不会自动参与查找。

## 省略参数时如何选择

| 调用条件 | 选择规则 |
| --- | --- |
| 显式给出 `order: expression` | 使用实参，按参数类型检查 |
| 省略参数，源码声明提供调用点默认宏 | 选定声明后展开该宏，检查结果类型 |
| 省略参数，无默认宏 | 优先转发当前泛型上下文中类型精确匹配的唯一 `given` |
| 上下文没有匹配项 | 查找唯一适用的 `@canonical` 提供者 |

提供者只能登记在能力的定义模块或实例头直接名义类型实参的定义模块。查找不会递归深入嵌套实参。若同一优先级有多份同样适用的证据，调用有歧义。改变导入顺序不能解决歧义，可以显式传入要用的那一份。

声明形如 `given evidence: Evidence = provider {}` 时，默认宏在声明处绑定名字，源码位置查询指向调用处。只保留参数类型的可调用签名按自身的规则处理省略参数，需要沿用原值时应显式转发。

## 可选证据与显式缺失

`given order: OrderEvidence | nil_t` 可以表示可选证据，前提是 `OrderEvidence` 是已确定的名义证据载体，`nil_t` 是当前条件实例的缺失类型。任意联合类型都不能仅凭包含 `nil_t` 就获得这项行为。

- 显式写 `order: nil` 时直接传入缺失值。
- 省略且无默认宏时，可以转发唯一匹配的普通或可选证据。转发可选参数会保留其中实际的 `nil`，可选参数不能隐式供给必需参数。
- 只有查完相关定义模块仍没有候选时，才隐式传入缺失值。歧义、身份未确定或提供者信息不完整仍会报错。

## 关联类型如何约束读写

接口可以用 `type Item` 声明一个由具体实现确定的类型。在接口内用 `Self.Item` 引用它，在泛型消费者中可通过 `I.Item` 引用同一见证的关联类型。

```el
interface Box {
	type Item
	fn get(): Self.Item
	fn put(value: Self.Item): Number
}

fn putBack(box: Box): Number {
	return box.put(box.get())
}
```

`putBack` 无需知道元素到底是数值还是文本。同一个盒子的 `get` 返回值恰好满足它的 `put` 参数要求。换成两个独立的盒子，单凭它们都满足 `Box`，无法证明 `left.put(right.get())` 合法。具体实现未知时，元素类型保持抽象，不能当作 `any` 随意写入。

## 值协议证据与 `@defaults`

相等（`==`）、哈希键（`keyEqual` 与 `hash` 成对）和全序（`compare`）同样作为值协议证据参与检查，由 `@defaults` 原子发布：哈希键协议要求 `keyEqual` 与 `hash` 一致成对提供，全序要求确定性反对称与传递性。对数值类型，只有满足键协议的精确子域（如 `Digital`）才能沿用默认相等与哈希键证据，宽 `Number` 与 `Analog` 不能隐式充当精确键。

## 依据与验证范围

本页依据[类型构造、能力与证据运输](https://github.com/steve02081504/el/blob/master/docs/spec/type-evidence.md)，调用与读写形式可对照[编译器回归用例](https://github.com/steve02081504/el/blob/master/tests/compiler-state/given-capabilities.el)。示例按合同推导，未编译或执行。另见[函数](functions.md)与[重载解析](overload-resolution.md)。
