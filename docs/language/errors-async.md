# 错误处理与异步

> 你熟悉的 `async` 和 `await`，在 EL 里不是关键字，只是标准库提供的两个宏；而普通函数调用本来就会等结果。按别的语言的直觉写，第一处就会对不上。

!!! abstract "🎯 读完这页，你能"
    - 用 `try`／`catch` 把失败接成一个值，并说出三种 `catch` 写法的区别
    - 判断一次调用、`spawn`、`async`／`await` 各自在什么时候等待
    - 用 `spawn` 启动并发，把任务里的错误接回 `try`

    <span class="el-chip">⏱ 约 18 分钟</span> <span class="el-chip">前置：[函数与闭包](functions.md)、[值与类型](values.md)</span>

## 先看一张对照表：别的语言怎么写，EL 怎么写

| 你可能想写 | 在 EL 里 | 原因 |
| --- | --- | --- |
| `async fn f()`、`async def f()` | `fn f()` | 异步性按实际调用自动推断，不标在签名上 |
| `await f()` | `f()` | 普通调用自动等待结果 |
| `await` 一个已保存的 Promise | `await(p)` 或 `p.get()` | `await` 是宏，只生成一次 `p.get()` |
| 把 Promise 存起来就已经开始等 | 不会 | 保存、传参、返回都不等待，只有 `get` 才挂起 |
| `try`／`catch` 是语句 | 是表达式，有值 | 可以直接写 `let x = try { … } catch { … }` |
| `throw` 只能抛错误对象 | 可以抛任意值 | 惯例仍是抛错误类的实例 |

==EL 里没有“异步函数”这种函数：一次调用会不会等，由它实际调用到什么决定。==先记住这一点，后面的宏就好理解了。

## 普通调用自动等待

普通调用一个可能挂起的函数时会自动等待结果，调用者随之被推断为异步；是否异步由实际调用与函数体共同决定，不需要也不允许在函数签名上标记。

```el
fn readBoth(first: Text, second: Text) {
	let a = readFileAs(formats.Text, first)
	let b = readFileAs(formats.Text, second)
	return a + b
}
```

这个函数里没有任何异步语法，但如果它调用的读取需要等待，整次调用就会等待。`@sync` 可以声明“这个接口不挂起”的要求，但它不会把异步实现变成同步实现。

??? question "先猜：`readBoth` 没写 `async`，它会等两次读取都完成吗？"
    会。普通调用自动等待；函数体里调用了需要等待的读取，整次调用就等待，调用者也被推断为异步。异步性不是签名上的标记，而是从实际调用传上来的。

## `throw` 与 `try`：失败是一种值

`throw` 把任意值作为错误抛出，惯例是抛一个错误类的实例。抛出后当前表达式的正常求值立即结束，控制权交给最近的 `catch`。

```el
fn requirePort(value: Number) {
	if (!(value >= 1 & value <= 65535)) throw RangeError()
	return value
}
```

`throw` 不产生可读取的结果（内部是 never 流），所以它常出现在分支或提前返回的位置。需要按条件抛错时，用 `if` 把控制流写清楚：

```el
// @external candidate: DynamicObject | nil_t
let config = if (candidate is nil_t) {
	throw StateError("missing config")
} else {
	candidate
}
```

`try { ... }` 的值是 try 块最后执行语句的值；某个 `catch` 接住异常时，值就是那个 catch 块最后执行语句的值。`finally` 一定会执行，但它的普通结果会被丢弃。没有 `catch` 接住的异常继续向外传播。

```el
// @external requirePort: fn(Number): Number
let port = try { requirePort(0) } catch (error: RangeError) { 8080 }
```

## `catch` 有三种写法，顺序有讲究

| 写法 | 含义 |
| --- | --- |
| `catch (e)` | 捕获全部异常，并把错误值绑到 `e` |
| `catch` | 捕获全部异常，不绑定错误值 |
| `catch (e: 类型)` | 只捕获该类型的异常，并把错误值绑到 `e` |

多个 `catch` 按从上到下的顺序匹配，第一个匹配的处理，后面的不再执行。带类型的 `catch` 要写在前面，不带类型（或类型为 `any`）的 `catch` 必须是最后一个。类型匹配走子类关系：`catch (e: Error)` 会接住 `Error` 本身及其子类。

```el
// @external loadSettings: fn(): DynamicObject
try {
	loadSettings()
} catch (error: StateError) {
	console.error.value(error)
} catch {
	console.stdout.writeLine("load failed")
}
```

## 标准库错误类型

下面这些类型都可以从 prelude 直接使用，不需要写 `import`。日常最常遇见的是 `Error`、`StateError`、`RangeError`、`AssertionError`、`ParseError`、`FileSystemError` 和 `NetworkError`。

`assert(condition, reason)` 是 prelude 提供的普通函数，条件为假时抛 `AssertionError`，原因就是第二个参数；条件为真时返回真值。它同时为后续代码建立缩窄。

```el
// @external requirePort: fn(Number): Number
let port = requirePort(8080)
assert(port > 0, "端口必须为正")
```

??? note "可选 · 深入：标准库错误类型清单"
    | 类型 | 关键字段 | 说明 |
    | --- | --- | --- |
    | `Error` | `name`、`message`、位置字段、`cause`、`errors`、`stack` | 错误基类，构造时捕获调用栈 |
    | `StateError` | `message`、`cause` | 继承 `Error`，对当前状态不合法的操作 |
    | `RangeError` | 无字段 | 越界、范围不合法 |
    | `AllocationError` | 无字段 | 分配失败 |
    | `EncodingError` | `message` | 文本无法编码成目标编码 |
    | `MatchError` | 无字段 | 模式匹配没有命中 |
    | `CompileError` | `message` | 编译期错误 |
    | `AssertionError` | `reason` | `assert` 失败时抛出 |
    | `CleanupError` | `cause`、`errors` | 清理阶段聚合的多个错误 |
    | `NetworkError` | `operation`、`detail`、`code` | 网络操作失败，来自 `el:network/` |
    | `FileSystemError` | `operation`、`location`、`reason` | 逻辑文件系统失败，来自 `el:filesystem/` |
    | `ParseError` | `offset`、`expected`、`contexts` | 文本解析失败，来自 `el:text/patterns` |

    语言规范第 7 章的目标清单比上面更长（`TypeError`、`TimeoutError`、`AggregateError` 等），源码里还没有这些类；各库会定义并导出自己的错误类型，写代码时以对应模块的导出为准。错误类也可以作为模块导出，跨模块共享同一套类型，见[模块与包](modules.md)。

## 清理：`finally` 一定执行

`finally` 用于保证清理一定执行，无论 try 块是正常完成、抛错还是提前 return。

```el
import { openFileReader } from "el:filesystem/low-level.el"

let reader = openFileReader("file:./data.txt")
try {
	let bytes = reader.read(32kd)
	console.stdout.writeLine("read ", bytes.size)
} finally {
	reader.close()
}
```

清理期间抛出的错误不会淹没原始错误：原始错误保留在 `cause`，后续清理错误按启动顺序收进 `errors`（`CleanupError` 就是这种聚合）。按现行规范，资源类型通过 `destructor()` 自动完成清理，不再要求通用资源类型提供 `close()`、`closed` 或 `withResource()` 样板；需要提前释放时直接结束使用（默认 `aggressive` 末次使用后析构）、结束词法作用域，或用 `del`/覆写结束拥有绑定。仅当关闭本身属于协议或领域操作时按需提供显式方法，且与 `destructor()` 共用幂等关闭状态；仅靠词法作用域保活的守卫、锁、租约或被动订阅标注 `@destruct(mode: "scope")`。异常离开作用域时的完整顺序见[生命周期与析构](lifetimes.md)。

`die_with(text)` 是普通标准库函数，用于报告致命诊断并终止进程；它不是可恢复的 `throw`，调用者不应该指望它进入普通 catch。

## 并发：`spawn` 与 `get`

要显式并发，用 `spawn` 启动独立任务；下一节的 `async { ... }` 宏在建立 callback 后调用它：

```el
fn readPair() {
	let first = spawn(() => readFileAs(formats.Text, "file:./a.txt"))
	let second = spawn(() => readFileAs(formats.Text, "file:./b.txt"))
	return first.get() + second.get()
}
```

`spawn(work)` 立即返回一个 Promise；`work` 在独立任务里运行，`spawn` 本身不等待，因此只调用 `spawn` 不会让调用者变成异步。`p.get()` 等待该 Promise 完成：成功时返回结果，失败时抛出保存的错误。Promise 可以作为普通值保存、传参和返回，只有调用 `get` 才等待。

多个任务的结果可以用 `promiseAll`、`promiseAny`、`race` 组合，它们返回新的 Promise：

```el
let first = spawn(() => readFileAs(formats.Text, "file:./a.txt"))
let second = spawn(() => readFileAs(formats.Text, "file:./b.txt"))
let pages = promiseAll(@[first, second]).get()
console.stdout.writeLine("loaded ", pages.count, " files")
```

## `async` 与 `await` 是宏，不是关键字

`async { ... }` 与 `await(p)` 是标准库提供的 Expr 宏，不是关键字。`async { ... }` 把块内容解析成一个新的零参 callback，再立即 `spawn` 它：表达式执行时活动就已经发布，返回 `Promise`，不等 callback 完成。`await(p)` 只生成一次 `p.get()`：接收者只求值一次，保留真实的成员选择、返回类型与类别、异常、挂起效果和来源生命周期，不额外复制 `Promise`，也不捕获错误。

默认标准库从 `el:concurrency/` 重导出这两个名字；关闭默认 prelude 或写自定义模块时，照常导入：

```el
import { async, await } from "el:concurrency/"
```

单个任务：

```el
let load = async {
	return readFileAs(formats.Text, "file:./data.txt")
}

let text = await(load)
console.stdout.writeLine(text.count)
```

要并发，先把活动都启动，再等待。`await` 写在第几行不改变启动时机：

```el
let first = async {
	return readFileAs(formats.Text, "file:./a.txt")
}
let second = async {
	return readFileAs(formats.Text, "file:./b.txt")
}

let a = await(first)
let b = await(second)
console.stdout.writeLine(a + b)
```

??? question "先猜：把 `await(first)` 挪到两个 `async` 块中间，`second` 会晚一点启动吗？"
    不会。`async { ... }` 一执行就启动任务并返回 Promise；`await` 只是等待。两个块各自的启动时机由它们自己的位置决定，和 `await` 写在哪无关。这也是“先把活动都启动，再等待”的理由。

- `async` 里的普通 `return` 属于那个 callback，不结束外围函数；需要跨出去时用[函数与闭包](functions.md)里的 `return ... from 外围函数`。
- `async` 建立的是独立 task。独立 task 不继承启动者的返回链，所以 callback 里对启动函数写 `return ... from` 没有有效目标；ELF 会检查这一点，运行时不能依赖它。
- 宏只生成普通的 `spawn` 与 `.get()` 调用，不改变 Promise、活动所有权、线程亲和、GC 根、取消或关闭语义，也不新增命名的 async 函数。
- `await(p)` 不捕获错误：`p` 失败时仍从 `await(p)` 或 `get()` 抛出保存的错误，照常由 `try`／`catch` 处理。结果本身还是 `Promise` 时要再等待一次。
- 普通调用仍然自动等待，因此不需要给每层函数加标记；`async` 只用于显式启动独立活动。

## 取消是协作式的

取消是协作式的：在自动等待的挂起点或显式检查点，运行时会抛出 `Cancelled` 错误，程序仍然执行 `finally` 和必要的析构。没有等待或检查点的计算循环可能长时间不响应取消，所以不要把它当成随时可以中断的线程终止。

## 完整例子：解析失败回退

用 `validateAndParseAs(formats.JSON, source)` 读取失败时抛 `ParseError`；`try` 表达式可以直接把“解析失败就退回空对象”写成一个值。

```el
import { formats, validateAndParseAs, DocumentValue } from "el:formats/"

fn settingsFrom(source: Text): DocumentValue {
	return try {
		validateAndParseAs(formats.JSON, source)
	} catch {
		DynamicObject()
	}
}

fn nameFrom(source: Text) {
	let config = settingsFrom(source)
	let value = try { config["name"] } catch { return "anonymous" }
	if (value is Text) return value
	return "anonymous"
}
```

`settingsFrom` 解析失败时返回空的动态对象。`nameFrom` 用文档值下标取成员；字段缺失得到 `nil`，非对象取字段会抛错，取值失败或成员不是 `Text` 时返回 `"anonymous"`。

## 带走这三样

- 普通调用自动等待；`async`／`await` 是宏，`await(p)` 只生成一次 `p.get()`，只有 `spawn` 返回的 Promise 在保存时不等待。
- `try` 是表达式，`catch` 从上到下匹配；带类型的写在前面，`throw` 可以抛任意值。
- 失败照常交给 `try`／`catch`；取消是协作式的，只在等待点或检查点响应。

## 下一站：[性能与底层优化](performance.md)

> 程序能跑、错误也接住了，可你怎么知道它慢在哪里、又该不该加优化标记？

- 主推进：[性能与底层优化](performance.md)：先测量，再决定改编译选项、写属性还是换执行策略。
- 想先练手：[测试](../stdlib/testing.md)：用 `check.throws` 断言一段代码抛出了预期类型的错误。
- 后面会用到：[集合与文本](../stdlib/collections.md)：集合写入失败、解析结果都通过这里讲的异常交付。
