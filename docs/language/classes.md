# 类与对象

> 同一个 `area()` 调用，一个对象返回 `9`，另一个返回 `0`——差别只在于方法前有没有 `virtual`。

!!! abstract "🎯 读完这页，你能"
    - 写出带字段、构造器、私有成员和方法的类
    - 判断一次赋值是复制还是共享，以及为什么必须写 `@assign`
    - 用 `virtual`／`override` 让方法按实际对象分派，用 `operator` 重载运算符

    <span class="el-chip">⏱ 约 15 分钟</span> <span class="el-chip">前置：[函数与闭包](functions.md)</span>

## 每个具名类都必须写明 `@assign`

```el
@assign(mode: "copy")
class PlanarPoint {
	let x: Number = 0
	let y: Number = 0

	constructor(x: Number = 0, y: Number = 0) {
		init this
		this.x = x
		this.y = y
	}

	fn squaredLength(): Number => x * x + y * y
	fn describe(): Text => `(${Text(x)}, ${Text(y)})`
}

let p = PlanarPoint(3, 4)

console.stdout.writeLine(p.squaredLength())   // 25
console.stdout.writeLine(p.describe())        // (3, 4)
```

- ==每个具名类都必须在声明前写 `@assign(mode: "copy")` 或 `@assign(mode: "shared")`==，明确普通赋值是复制还是共享；没有默认值，缺了会被拒绝。
- 字段用 `let` 或 `const` 在类体里声明；`init this` 执行尚未初始化字段的声明初值，构造器随后给字段赋值。函数体为空或只包含 `super` 语句的构造器可以省略 `init this`，等价于在函数末尾自动执行 `init this`；包含其他语句的构造器仍应显式写出 `init this`。字段在构造时赋值之后类型固定，只有显式声明为 `any` 的字段例外；固定类型不表示固定值，同类型的后续赋值仍然允许。
- 每条正常构造出口都必须能证明所有字段已初始化；构造器里的裸 `return` 是提前完成构造，不允许返回替代值。
- 实例用 `PlanarPoint(3, 4)` 创建，不用 `new`。方法声明与普通函数相同；读字段、调用同类方法时可以省略 `this.`，参数或局部变量与字段同名时会给出定位警告，显式写 `this.x` 消歧。

## copy 与 shared：赋值后是一个对象还是两个

??? question "先猜：`let b = a` 之后改 `b.x`，`a.x` 会跟着变吗？"
    看类的 `@assign` 模式。`copy` 不会，`shared` 会——赋值是复制还是共享由类声明决定，而不是由变量的写法决定。

```el
// @external PlanarPoint: type
let a = PlanarPoint(1, 2)
let b = a
b.x = 9

console.stdout.writeLine(a.x)   // 1：copy 类型，b 是独立对象
```

```el
@assign(mode: "shared")
class Counter {
	let #count: Number = 0

	constructor(start: Number = 0) {
		init this
		this.#count = start
	}

	fn increment() {
		this.#count += 1
		return this.#count
	}

	fn value(): Number => this.#count
}

let c1 = Counter(0)
let c2 = c1
c2.increment()

console.stdout.writeLine(c1.value())   // 1：shared，两个名字指向同一对象
```

- copy 类型的赋值产生独立对象，具体复制深度由该类型的复制构造决定，不承诺默认深拷贝。
- shared 类型赋值复制引用；所有使用者都不再需要时才析构一次。
- unique 类型保持独占所有权，不允许隐式复制或共享，只能通过移动或显式接管转移。
- 这些模式同样作用于普通参数传递与返回值；显式 `take` 仍按接管协议处理。

!!! example "动手 30 秒"
    把 `PlanarPoint` 的 `@assign(mode: "copy")` 改成 `"shared"`，再跑上面 `let b = a; b.x = 9` 的片段。看到 `a.x` 输出 `9` 而不是 `1`，就说明赋值从复制变成了共享。

## 私有成员以 `#` 开头

```el
@assign(mode: "shared")
class Account {
	let #balance: Number = 0

	fn deposit(amount: Number) {
		this.#balance += amount
	}

	fn balance(): Number => this.#balance
}

let account = Account()
account.deposit(50)
console.stdout.writeLine(account.balance())   // 50
// account.#balance                           // 编译错误：声明类之外不能访问
```

- 成员默认公开；以 `#` 开头的字段、方法和访问器是私有成员，只有声明它的类内部可以访问。
- 子类不能访问父类的私有槽；同名私有成员按声明类区分，公开 `x` 与私有 `#x` 可以共存。
- `account["#balance"]` 是普通的动态字符串键访问，不访问私有槽。

## 继承：没有 `virtual` 就没有动态分派

??? question "先猜：把 `Square` 赋给 `Shape` 类型的变量后，`area()` 用哪份实现？"
    有 `virtual` 时按实际对象，返回 `9`；没有 `virtual` 时按静态接收者类型，返回基类的 `0`。分派方式由方法声明决定，变量声明类型只在静态分派时起作用。

```el
@assign(mode: "copy")
class Shape {
	virtual fn area(): Number => 0
}

@assign(mode: "copy")
class Square extends Shape {
	let side: Number = 3

	override fn area(): Number => side * side
}

let shape: Shape = Square()
console.stdout.writeLine(shape.area())   // 9：virtual 按实际对象分派
```

- 继承写 `class Child extends Parent { ... }`；多继承用逗号列出多个基类。
- 方法默认是静态分派：没有 `virtual` 时按静态接收者类型选实现，派生类的同名方法不会自动变成虚调用。覆盖虚方法必须写 `override`；参数列表必须与基声明逐参数相同，返回类型可以是基声明返回类型的名义子类。
- 接口是编译期结构匹配：成员形状与效果合同符合就满足，不要求显式写 `implements`。

静态分派的反例：

```el
@assign(mode: "copy")
class A {
	fn name(): Text => "A"
}

@assign(mode: "copy")
class B extends A {
	fn name(): Text => "B"
}

let a: A = B()
console.stdout.writeLine(a.name())   // A：没有 virtual，按静态接收者分派
```

## 运算符写在类里，用 `operator` 声明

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
		return Vec2(x + rhs.x, y + rhs.y)
	}

	operator ==(rhs: Vec2): Bool {
		return (x == rhs.x) & (y == rhs.y)
	}
}

let sum = Vec2(1, 2) + Vec2(3, 4)

console.stdout.writeLine(sum.x)                // 4
console.log.value(Vec2(1, 2) == Vec2(1, 2))    // t
```

- 类内运算符声明成成员，左侧接收者是 `this`，第一个参数是右侧操作数。
- `operator +`、`operator -`、`operator *`、`operator /`、`operator ^`、`operator ==`、`operator <` 等都可以重载；`===`／`!==` 的对象身份比较与 `is`／`isnot` 的类型判断不被重载改变。
- 运算符也可以在类外声明，第一个参数显式接收左操作数；候选按普通重载规则选择。`&`／`|` 的显式值重载按参数模式求值。普通右参在调用前求值，`lazy` 右参在首次读取时求值。

完整的声明形式、转换与候选规则见[运算符与表达式](operators.md#operator-overloading)。

## 用 `let` 添加动态字段，用 `del` 移除 {#bag-label}

包裹上原本写着“普通”。临时贴上一张同名标签，撕掉后还能看见原来的字。下面的 `Bag` 用 `@dynamic` 启用这种遮蔽规则。

```el
@assign(mode: "shared")
@dynamic
class Bag {
	let label: Text = "普通"
}

let bag = Bag()
let bag.label: Text | nil_t = "易碎"
console.stdout.writeLine(bag.label)
bag.label = nil
console.stdout.writeLine(bag.label ? "未填写")
del bag.label
console.stdout.writeLine(bag.label)
```

按默认动态字段规则，预期输出为

```text
易碎
未填写
普通
```

第二行中临时标签还在，内容为 `nil`，所以 `?` 选取备用文字。第三行之前执行了 `del`，查找才会回到类里的 `label`。再执行一次 `del bag.label` 会得到 `f`，固定字段依然存在。

要给包裹加重量，先写 `let bag.weight = 3`，以后用 `bag.weight = 4` 更新。普通赋值不能凭空增加字段。类型可以从初值推断，上例显式写出联合类型是为了以后能写入 `nil`。

## 类实例与对象字面量差在哪

```el
// @external PlanarPoint: type
let p = PlanarPoint(1, 2)                    // 具名类实例
let o = @{ name: "Ada", age: 36 }      // 匿名对象字面量

let q = o
q.age = 37

console.stdout.writeLine(o.age)        // 37：字面量默认 shared
// o.city = "London"                   // 编译错误：闭合对象没有这个字段
```

- `PlanarPoint(1, 2)` 是声明的类实例，拥有类的方法、继承关系与显式配置的 `@assign` 模式。
- `@{ name: "Ada" }` 创建匿名、封闭类的实例：默认 shared，有可观察身份，声明字段可写，但没有方法、没有继承，字段集合固定不能增删。
- 字面量内重复键是编译错误；裸标识符字段 `@{ name }` 等价于 `name: name`。
- 需要开放键表时使用 `@dynamic` 类，或标准库函数 `dynamicObject(source)` 创建动态对象的浅快照。

## 构造与析构：谁负责初始化，谁负责清理

```el
@assign(mode: "shared")
@destruct(mode: "scope")
class Session {
	let #id: Text = ""

	constructor(id: Text) {
		init this
		this.#id = id
	}

	fn id(): Text => this.#id

	destructor() {
		// 清理仍然持有的资源；已关闭的资源不能重复释放
	}
}
```

- 构造器必须自己完成全部正常出口的字段与基类初始化义务（自身及所有传递基类均无实例字段、无动态字段且无显式构造/析构及回收处理器的递归平凡空基类可省略 `super`）；部分构造失败时，按逆序清理已经成功完成的部分，不执行未完成整体的析构。
- 析构函数用 `destructor()` 声明，本身不带属性；析构策略标在类声明上，可选 `aggressive`、`statement` 和 `scope`。默认 `aggressive` 允许在最后一次使用后析构，后两者分别等到语句结束和名称作用域结束。
- 析构策略的强度顺序为 `aggressive < statement < scope`。有基类时，派生类继承全部直接基类中的最强策略作为下界；未标注时沿用该下界，声明更弱的策略会编译报错。
- 资源类型通过 `destructor()` 自动清理，不要求一律提供 `close()` 样板；只在关闭本身具有协议或领域语义时才按需提供显式关闭方法，并避免把 GC 回收当作确定性释放。禁止复活正在析构的对象，也不能把它的引用保存到析构过程之外继续使用。
- 没有自定义析构时，默认析构按构造逆序清理成员与基类；自定义析构主体不取消应执行的成员清理。

!!! warning "常见坑：三个会直接报错或静默出错的地方"
    - **忘了 `@assign`。** 声明处直接拒绝；具名类没有默认赋值策略，`copy`、`shared`、`unique` 必须显式三选一。
    - **以为对象字面量是副本。** `let q = o` 之后改 `q.age`，`o.age` 也跟着变，因为字面量默认 shared。要独立对象就显式遍历复制，或改用 copy 类型的具名类。
    - **以为同名方法就是多态。** 变量声明类型是基类、方法又没有 `virtual` 时，调用的是基类实现；看到“明明派生类重写了却还走父类”就检查这里。

多继承、接口和动态字段还有几条边界，不影响主线，需要时再展开：

??? note "可选 · 深入：多继承与动态字段的边界"
    菱形继承默认保留独立的基类子对象，不会自动合并。基类构造用 `super<Base>(args)` 指定是哪一支；只有一个直接基类时可以省略尖括号，重复路径用 `super<Left, Root>(args)`。

    `del` 的返回值只说明动态表里是否移除了条目。其他地方仍可能持有字段原先引用的对象。详见[动态字段的查找顺序](../reference/language/classes.md#dynamic-fields)。

## 带走这三样

- 每个具名类写 `@assign`：`copy` 赋值产生独立对象，`shared` 赋值共享同一个对象。
- 方法默认静态分派，`virtual` 加 `override` 才按实际对象分派；运算符用 `operator` 声明。
- 私有成员用 `#`；`@dynamic` 类用 `let`／`del` 管理动态字段；构造器负责初始化，析构器负责清理资源。

## 下一站：内存布局与 GC 钩子

> 类声明好了，它在内存里长什么样？字段顺序、对齐和大小能改吗？

- 主推进：[内存布局与 GC 钩子](memory-layout.md)：查出字段偏移与大小，用 `@layout` 改写布局，并搞清回收钩子何时运行。
- 想先练手：[命令行工具](../practice/cli-tool.md)：用类、集合与错误处理写一个能跑的小程序。
