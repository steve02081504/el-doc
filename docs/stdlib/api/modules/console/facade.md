# console/facade.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/console.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [ConsoleInputPort.isTTY](#api-ccb3fadaed7b080568fb)
- [ConsoleInputPort.supportsAnsi](#api-2ce95abce8884c0190ff)
- [ConsoleInputPort.readAs](#api-9e35bff3f1a3cb34dff2)
- [ConsoleInputPort.readAs~key](#api-f5d10a20aab0e4d0f5d6)
- [ConsoleInputPort.readAs~localized](#api-2be82159c61deced4686)
- [ConsoleInputPort.readLineAs](#api-00d315c84b632c0dbea0)
- [ConsoleInputPort.readLineAs~key](#api-0da505a7e456a47368b9)
- [ConsoleInputPort.readLineAs~localized](#api-40dacde7307346e1fb95)
- [ConsolePort.channel](#api-4b82c445007a4ad3eb60)
- [ConsolePort.isTTY](#api-8a808ef9be8eea53ac99)
- [ConsolePort.supportsAnsi](#api-1e14baa2ed802955a261)
- [ConsolePort.writeText](#api-fae6bc208bf9391a9866)
- [ConsolePort.write](#api-54304963a81ae8272c7a)
- [ConsolePort.writeLine](#api-e81005183e8ea76848da)
- [ConsolePort.writeBytes](#api-fe5fbcd5c1d1a9dfc277)
- [ConsolePort.emit](#api-74e095bfa3652f82157f)
- [ConsoleLevelPort.level](#api-2bc02e9669478eb95148)
- [ConsoleLevelPort.channel](#api-2a13aa2e4751d13d3f75)
- [ConsoleLevelPort.enabled](#api-f6892480137e18260442)
- [ConsoleLevelPort.operator](#api-975f263a222f7699e4e2)
- [ConsoleLevelPort.value~snapshot](#api-4f80af39229b7be2b8ea)
- [ConsoleLevelPort.value~value](#api-0cfa9b1274a2860fc25e)
- [ConsoleFacade.stdin](#api-f8dcccc707db3d761e8e)
- [ConsoleFacade.readAs](#api-9ad125536bfe9261e195)
- [ConsoleFacade.readLineAs](#api-08cb3f558c1c890788f9)
- [ConsoleFacade.terminal](#api-6e7e9a06385c94551989)
- [ConsoleFacade.stdout](#api-d561aca3c282a561a29d)
- [ConsoleFacade.stderr](#api-65f237ddbf56eb1f2356)
- [ConsoleFacade.log](#api-92438e496693c0cffd45)
- [ConsoleFacade.info](#api-a2bee699cc550babdfbb)
- [ConsoleFacade.warning](#api-580597298bc5bf52b50c)
- [ConsoleFacade.error](#api-1e98a963c922a8010dcc)
- [ConsoleFacade.fatal](#api-ea2f5c4637892df4ad82)
- [ConsoleFacade.debug](#api-c49cfbb9a0f6d0235a35)
- [ConsoleFacade.trace](#api-d101bdd8b41f988731ea)
- [ConsoleFacade.enabled](#api-a56189a904459d7e2b3b)
- [ConsoleFacade.capture](#api-e6bf6c1b6908518cacea)

## 控制台输出与日志 {#api-625df3bb66413ba4ff2c}

源码：`src/stdlib/console/facade.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L1)

提供 stdout/stderr 文本与字节输出、分级消息、结构化值展示及捕获接口。

## ConsoleInputPort {#api-81b920eaf28d6a885747}

源码：`src/stdlib/console/facade.el:64` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L64)

控制台输入端口；通过当前目标查询能力并使用解析器读取输入。

```el-signature
@assign(mode: "shared") class ConsoleInputPort
```

### 示例：使用示例

```el
let input = console.stdin
```

## ConsoleInputPort.isTTY {#api-ccb3fadaed7b080568fb}

源码：`src/stdlib/console/facade.el:72` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L72)

当前输入端是否为终端。

```el-signature
get isTTY(): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：使用示例

```el
let terminal = console.stdin.isTTY
```

## ConsoleInputPort.supportsAnsi {#api-2ce95abce8884c0190ff}

源码：`src/stdlib/console/facade.el:78` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L78)

当前输入端是否支持 ANSI。

```el-signature
get supportsAnsi(): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：使用示例

```el
let ansi = console.stdin.supportsAnsi
```

## ConsoleInputPort.readAs {#api-9e35bff3f1a3cb34dff2}

源码：`src/stdlib/console/facade.el:88` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L88)

使用解析器从当前目标的输入会话读取并返回解析结果。

```el-signature
@optimize(using: optimizeIntegerInput, contextual: t, data: @{ numberLiteral: 0, inputPermit: unobservedInputFailure, projectArguments: t })
	fn readAs(parser)
```

**参数**：parser 输入解析器。

**返回值**：解析器返回的值。

**失败与异常**：输入会话正在使用或读取、解析失败时传播异常。

### 示例：使用示例

```el
import { decimal } from "el:text/parsing/tokens.el"
let value = console.stdin.readAs(decimal(Number where { it >= 0 & it <= 100 }))
```

## ConsoleInputPort.readAs~key {#api-f5d10a20aab0e4d0f5d6}

源码：`src/stdlib/console/facade.el:98` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L98)

使用当前 ConsoleFacade 的 i18n 服务显示提示并读取。同一终端上的积压输入会在显示前清理。

```el-signature
@optimize(using: optimizeIntegerInput, contextual: t, data: @{ numberLiteral: 0 })
	fn readAs(parser, key: Text, parameters = nil)
```

**参数**：parser 输入解析器。

**参数**：key 提示消息的 i18n 键。

**参数**：parameters 提示消息的具名参数。

### 示例：用已注册的提示键读取

```el
let value = console.stdin.readAs(parsers.integer(), "app.enterNumber", parameters: @{label: "A"})
```

## ConsoleInputPort.readAs~localized {#api-2be82159c61deced4686}

源码：`src/stdlib/console/facade.el:108` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L108)

显示已选本地化内容并读取。

```el-signature
@optimize(using: optimizeIntegerInput, contextual: t, data: @{ numberLiteral: 0 })
	fn readAs(parser, prompt: LocalizedMessage | LocalizedContent)
```

**参数**：parser 输入解析器。

**参数**：prompt 显示在标准输出的本地化消息或组合内容。

### 示例：使用已选择的本地化提示（prompt 是调用方提供的提示文本）

```el
// @external prompt: LocalizedMessage | LocalizedContent
let value = console.stdin.readAs(parsers.integer(), prompt)
```

## ConsoleInputPort.readLineAs {#api-00d315c84b632c0dbea0}

源码：`src/stdlib/console/facade.el:117` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L117)

消费一行输入，再用解析器匹配整行。换行符不传给解析器。

```el-signature
fn readLineAs(parser)
```

**参数**：parser 支持整段文本解析的解析器。

**失败与异常**：读取、输入结束或整行解析失败时传播异常。

### 示例：读取 80 到 560 的整数

```el
let value = console.stdin.readLineAs(parsers.decimal(Integer where { it >= 80 & it <= 560 }))
```

## ConsoleInputPort.readLineAs~key {#api-0da505a7e456a47368b9}

源码：`src/stdlib/console/facade.el:126` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L126)

用 i18n 键显示提示，再读取并解析整行。

```el-signature
fn readLineAs(parser, key: Text, parameters = nil)
```

**参数**：parser 支持整段文本解析的解析器。

**参数**：key 提示消息的 i18n 键。

**参数**：parameters 提示消息的具名参数。

### 示例：用已注册的提示键读取

```el
let value = console.stdin.readLineAs(parsers.integer(), "app.enterNumber", parameters: @{label: "A"})
```

## ConsoleInputPort.readLineAs~localized {#api-40dacde7307346e1fb95}

源码：`src/stdlib/console/facade.el:135` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L135)

显示已选本地化内容，再读取并解析整行。

```el-signature
fn readLineAs(parser, prompt: LocalizedMessage | LocalizedContent)
```

**参数**：parser 支持整段文本解析的解析器。

**参数**：prompt 显示在标准输出的本地化消息或组合内容。

### 示例：使用已选择的本地化提示（prompt 是调用方提供的提示文本）

```el
// @external prompt: LocalizedMessage | LocalizedContent
let value = console.stdin.readLineAs(parsers.integer(), prompt)
```

## ConsolePort {#api-1e5cdfe9e38e075d126d}

源码：`src/stdlib/console/facade.el:189` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L189)

控制台逻辑输出端口；每次操作解析当前目标。

```el-signature
export @assign(mode: "shared") class ConsolePort
```

### 示例：使用示例

```el
let output = console.stdout
```

## ConsolePort.channel {#api-4b82c445007a4ad3eb60}

源码：`src/stdlib/console/facade.el:197` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L197)

此端口的逻辑通道。

```el-signature
get channel(): ConsoleChannel
```

**返回类型**：[`ConsoleChannel`](../../types.md#api-014dddb6e6d5af8b8537)

### 示例：使用示例

```el
let channel = console.stdout.channel
```

## ConsolePort.isTTY {#api-8a808ef9be8eea53ac99}

源码：`src/stdlib/console/facade.el:203` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L203)

当前目标对应输出端是否为终端。

```el-signature
get isTTY(): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：使用示例

```el
let terminal = console.stdout.isTTY
```

## ConsolePort.supportsAnsi {#api-1e14baa2ed802955a261}

源码：`src/stdlib/console/facade.el:209` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L209)

当前目标对应输出端是否支持 ANSI。

```el-signature
get supportsAnsi(): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：使用示例

```el
let ansi = console.stdout.supportsAnsi
```

## ConsolePort.writeText {#api-fae6bc208bf9391a9866}

源码：`src/stdlib/console/facade.el:218` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L218)

将已确定的文本直接写到对应通道，不调用任意值的文本转换。

```el-signature
@optimize(using: optimizeOutput, contextual: t, data: @{ operation: "writeText", segment: consoleOutputSegment, textLiteral: "" })
	@effects(ConsoleAccess)
	@discardable fn writeText(text: Text): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

**参数**：text 要输出的文本。

**返回值**：写入对象的底层 Dyte 数。

### 示例：输出已有文本

```el
console.stdout.writeText("already text")
```

## ConsolePort.write {#api-54304963a81ae8272c7a}

源码：`src/stdlib/console/facade.el:232` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L232)

将参数依次转换为文本写到对应通道，不追加换行或分隔符。

```el-signature
@optimize(using: optimizeDecimalOutput, contextual: t, data: @{ operation: "write", segment: consoleOutputSegment, counter: decimalCounter, numberLiteral: 0, textLiteral: "" })
	@discardable fn write(...values): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

**参数**：values 要按顺序输出的值。

**返回值**：写入对象的底层 Dyte 数。

### 示例：写出不换行文本

```el
console.stdout.write("ready")
```

## ConsolePort.writeLine {#api-e81005183e8ea76848da}

源码：`src/stdlib/console/facade.el:241` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L241)

将参数依次转换为文本并写到对应通道，最后追加一个 LF。

```el-signature
@optimize(using: optimizeDecimalOutput, contextual: t, data: @{ operation: "writeLine", segment: consoleOutputSegment, counter: decimalCounter, numberLiteral: 0, textLiteral: "" })
	@discardable fn writeLine(...values): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

**参数**：values 要按顺序输出的值；参数之间不自动插入分隔符。

**返回值**：写入对象的底层 Dyte 数，包含末尾 LF。

### 示例：输出计数

```el
console.stdout.writeLine("count: ", 3)
```

## ConsolePort.writeBytes {#api-fe5fbcd5c1d1a9dfc277}

源码：`src/stdlib/console/facade.el:251` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L251)

将字节缓冲原样写到对应通道，不进行文本编码。

```el-signature
@effects(ConsoleAccess)
	@discardable fn writeBytes(bytes: Buffer): Number
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)

**参数**：bytes 要输出的字节缓冲。

**返回值**：写入对象的底层 Dyte 数。

### 示例：写出字节缓冲

```el
import { Buffer } from "el:streams/buffer.el"
console.stdout.writeBytes(Buffer.from(@[72, 105]))
```

## ConsolePort.emit {#api-74e095bfa3652f82157f}

源码：`src/stdlib/console/facade.el:264` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L264)

将值作为数据记录发送到对应通道，不转换成文本或结构化展示记录。

```el-signature
@effects(ConsoleAccess)
	fn emit(value): nil_t
```

**返回类型**：[`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

**参数**：value 要发送的数据值。

**返回值**：nil。

### 示例：发送数据记录

```el
console.stdout.emit(@{ status: "ready" })
```

## capture {#api-db1d137769d65c8ddae2}

源码：`src/stdlib/console/facade.el:303` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L303)

在临时控制台目标中执行回调，并返回回调结果与捕获的输出记录。

```el-signature
export fn capture(work, latePolicy: ConsoleLatePolicy = ConsoleLatePolicy.Forward, maxRecords: Number | nil_t = nil)
```

**参数**：work 要执行的无参回调。

**参数**：latePolicy 捕获结束后迟到记录的转发或拒绝策略。

**参数**：maxRecords 可选的记录数量上限；省略时不设置该上限。

**返回值**：包含回调结果与 CapturedOutput 的对象。

**失败与异常**：回调或捕获缓冲操作失败时传播原异常。

### 示例：捕获标准输出

```el
import { capture } from "el:console/"
let captured = capture(() => console.stdout.writeLine("ready"))
console.stdout.writeLine(captured.output.records.count)
```

## ConsoleLevelPort {#api-82d3368b956700e55610}

源码：`src/stdlib/console/facade.el:319` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L319)

可调用的等级端口，发送本地化消息或结构化展示记录。

```el-signature
export @assign(mode: "shared") class ConsoleLevelPort
```

### 示例：使用示例

```el
console.info.value(@{ count: 3 })
```

## ConsoleLevelPort.level {#api-2bc02e9669478eb95148}

源码：`src/stdlib/console/facade.el:336` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L336)

此端口的日志等级。

```el-signature
get level(): ConsoleLevel
```

**返回类型**：[`ConsoleLevel`](model.md#api-bcca0db28d7f511b4f1f)

### 示例：使用示例

```el
let level = console.info.level
```

## ConsoleLevelPort.channel {#api-2a13aa2e4751d13d3f75}

源码：`src/stdlib/console/facade.el:342` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L342)

此端口的默认通道。

```el-signature
get channel(): ConsoleChannel
```

**返回类型**：[`ConsoleChannel`](../../types.md#api-014dddb6e6d5af8b8537)

### 示例：使用示例

```el
let channel = console.info.channel
```

## ConsoleLevelPort.enabled {#api-f6892480137e18260442}

源码：`src/stdlib/console/facade.el:349` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L349)

查询此端口的等级是否被当前筛选器和纯上下文规则允许。

```el-signature
fn enabled(): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

**返回值**：是否启用。

### 示例：使用示例

```el
let active = console.info.enabled()
```

## ConsoleLevelPort.operator {#api-975f263a222f7699e4e2}

源码：`src/stdlib/console/facade.el:358` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L358)

发送本地化消息 key 或已构造的本地化内容，并附带参数对象。

```el-signature
operator call(message: Text | LocalizedMessage | LocalizedContent, parameters = @{}): nil_t
```

**返回类型**：[`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

**参数**：message 消息 key、LocalizedMessage 或 LocalizedContent。

**参数**：parameters 用于本地化消息的字段值。

**返回值**：nil。

### 示例：发送带计数参数的消息

```el
console.info("task.done", @{ count: 3 })
```

<span id="api-16a5a6805cf2bf2d045d"></span>

## ConsoleLevelPort.value~snapshot {#api-4f80af39229b7be2b8ea}

源码：`src/stdlib/console/facade.el:374` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L374)

将已有安全快照作为指定等级的结构化展示记录发送。

```el-signature
fn value(snapshot: ConsoleValueSnapshot, channel: ConsoleChannel = this.#channel): nil_t
```

**返回类型**：[`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

**参数**：snapshot 已构造的展示快照。

**参数**：channel 输出通道，默认使用此等级端口的通道。

**返回值**：nil。

### 示例：输出结构化快照

```el
import { consoleSnapshot } from "el:console/"
console.info.value(consoleSnapshot(@{ count: 3 }))
```

## ConsoleLevelPort.value~value {#api-0cfa9b1274a2860fc25e}

源码：`src/stdlib/console/facade.el:389` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L389)

获取值的安全快照并作为结构化展示记录发送，不调用 getter、转换或迭代器。

```el-signature
fn value(borrow value, channel: ConsoleChannel = this.#channel): nil_t
```

**返回类型**：[`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

**参数**：value 要展示的值。

**参数**：channel 输出通道，默认使用此等级端口的通道。

**返回值**：nil。

### 示例：展示结构化值

```el
console.info.value(@{ count: 3, names: @["Ada", "Grace"] })
```

## ConsoleFacade {#api-b279f598543f0f517e5b}

源码：`src/stdlib/console/facade.el:404` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L404)

控制台入口，提供输入、输出端口、等级端口和捕获操作。

```el-signature
export @assign(mode: "shared") class ConsoleFacade
```

??? note "完整声明与属性"

	```el-signature
	@optimize(isolated: @[
		@{ call: console.stdout.write(LiteralTextProvider), using: writeOutput },
		@{ call: console.stderr.write(LiteralTextProvider), using: writeError },
		@{ call: console.stdout.writeLine(LiteralTextProvider), using: writeOutputLine },
		@{ call: console.stderr.writeLine(LiteralTextProvider), using: writeErrorLine },
		@{ call: console.stdout.write(LiteralNumber), using: writeOutputNumber },
		@{ call: console.stderr.write(LiteralNumber), using: writeErrorNumber },
		@{ call: console.stdout.writeLine(LiteralNumber), using: writeOutputNumberLine },
		@{ call: console.stderr.writeLine(LiteralNumber), using: writeErrorNumberLine },
		@{ call: console.trace.value(LiteralNumber), using: displayNumber },
		@{ call: console.debug.value(LiteralNumber), using: displayNumber },
		@{ call: console.log.value(LiteralNumber), using: displayNumber },
		@{ call: console.info.value(LiteralNumber), using: displayNumber },
		@{ call: console.warning.value(LiteralNumber), using: displayNumber },
		@{ call: console.error.value(LiteralNumber), using: displayNumber },
		@{ call: console.fatal.value(LiteralNumber), using: displayNumber }
	])
	export @assign(mode: "shared") class ConsoleFacade
	```

### 示例：使用示例

```el
console.stdout.writeLine("ready")
```

## ConsoleFacade.stdin {#api-f8dcccc707db3d761e8e}

源码：`src/stdlib/console/facade.el:428` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L428)

输入端口。

```el-signature
get stdin(): ConsoleInputPort
```

**返回类型**：[`ConsoleInputPort`](facade.md#api-81b920eaf28d6a885747)

### 示例：使用示例

```el
let input = console.stdin
```

## ConsoleFacade.readAs {#api-9ad125536bfe9261e195}

源码：`src/stdlib/console/facade.el:434` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L434)

通过 stdin 读取，保留输入会话和当前目标的提示行为。

```el-signature
@optimize(using: optimizeIntegerInput, contextual: t, data: @{ numberLiteral: 0, inputPermit: unobservedInputFailure, projectArguments: t })
	fn readAs(parser)
```

### 示例：读取整数

```el
let value = console.readAs(parsers.integer())
```

## ConsoleFacade.readLineAs {#api-08cb3f558c1c890788f9}

源码：`src/stdlib/console/facade.el:443` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L443)

通过 stdin 消费一行并解析。

```el-signature
fn readLineAs(parser)
```

### 示例：读取整数

```el
let value = console.readLineAs(parsers.integer())
```

## ConsoleFacade.terminal {#api-6e7e9a06385c94551989}

源码：`src/stdlib/console/facade.el:452` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L452)

直接读写进程的控制终端。无终端时读写抛错，不回退到标准流。

```el-signature
get terminal(): ConsoleTerminal
```

**返回类型**：[`ConsoleTerminal`](../../types.md#api-ab6fbaabf47ba4e8c485)

### 示例：取得控制终端

```el
let terminal = console.terminal
```

## ConsoleFacade.stdout {#api-d561aca3c282a561a29d}

源码：`src/stdlib/console/facade.el:485` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L485)

标准输出逻辑端口；每次操作使用当前控制台目标。

```el-signature
@optimize(data: @{ segment: consoleOutputSegment })
	get stdout(): ConsolePort
```

**返回类型**：[`ConsolePort`](facade.md#api-1e5cdfe9e38e075d126d)

### 示例：输出一行

```el
console.stdout.writeLine("ready")
```

```text
ready
```

## ConsoleFacade.stderr {#api-65f237ddbf56eb1f2356}

源码：`src/stdlib/console/facade.el:493` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L493)

标准错误逻辑端口；每次操作使用当前控制台目标。

```el-signature
@optimize(data: @{ segment: consoleOutputSegment })
	get stderr(): ConsolePort
```

**返回类型**：[`ConsolePort`](facade.md#api-1e5cdfe9e38e075d126d)

### 示例：输出一行错误信息

```el
console.stderr.writeLine("failed")
```

## ConsoleFacade.log {#api-92438e496693c0cffd45}

源码：`src/stdlib/console/facade.el:500` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L500)

日志等级端口，用于本地化消息或结构化展示。

```el-signature
get log(): ConsoleLevelPort
```

**返回类型**：[`ConsoleLevelPort`](facade.md#api-82d3368b956700e55610)

### 示例：发送 log 等级消息

```el
console.log("cache.hit", @{ key: "index" })
```

## ConsoleFacade.info {#api-a2bee699cc550babdfbb}

源码：`src/stdlib/console/facade.el:506` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L506)

信息等级端口；直接调用时第一个参数是本地化消息 key。

```el-signature
get info(): ConsoleLevelPort
```

**返回类型**：[`ConsoleLevelPort`](facade.md#api-82d3368b956700e55610)

### 示例：发送信息消息

```el
console.info("task.done", @{ count: 3 })
```

## ConsoleFacade.warning {#api-580597298bc5bf52b50c}

源码：`src/stdlib/console/facade.el:512` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L512)

警告等级端口。

```el-signature
get warning(): ConsoleLevelPort
```

**返回类型**：[`ConsoleLevelPort`](facade.md#api-82d3368b956700e55610)

### 示例：发送警告消息

```el
console.warning("cache.stale", @{})
```

## ConsoleFacade.error {#api-1e98a963c922a8010dcc}

源码：`src/stdlib/console/facade.el:518` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L518)

错误等级端口。

```el-signature
get error(): ConsoleLevelPort
```

**返回类型**：[`ConsoleLevelPort`](facade.md#api-82d3368b956700e55610)

### 示例：发送错误消息

```el
console.error("http.failed", @{ status: 500 })
```

## ConsoleFacade.fatal {#api-ea2f5c4637892df4ad82}

源码：`src/stdlib/console/facade.el:524` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L524)

致命错误等级端口。

```el-signature
get fatal(): ConsoleLevelPort
```

**返回类型**：[`ConsoleLevelPort`](facade.md#api-82d3368b956700e55610)

### 示例：发送 fatal 等级消息

```el
console.fatal("app.unrecoverable", @{})
```

## ConsoleFacade.debug {#api-c49cfbb9a0f6d0235a35}

源码：`src/stdlib/console/facade.el:530` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L530)

调试等级端口。

```el-signature
get debug(): ConsoleLevelPort
```

**返回类型**：[`ConsoleLevelPort`](facade.md#api-82d3368b956700e55610)

### 示例：发送调试消息

```el
console.debug("cache.miss", @{ key: "index" })
```

## ConsoleFacade.trace {#api-d101bdd8b41f988731ea}

源码：`src/stdlib/console/facade.el:536` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L536)

跟踪等级端口。

```el-signature
get trace(): ConsoleLevelPort
```

**返回类型**：[`ConsoleLevelPort`](facade.md#api-82d3368b956700e55610)

### 示例：发送跟踪消息

```el
console.trace("request.start", @{ path: "/" })
```

## ConsoleFacade.enabled {#api-a56189a904459d7e2b3b}

源码：`src/stdlib/console/facade.el:545` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L545)

查询指定等级是否被此 facade 的筛选器和纯上下文规则允许。

```el-signature
fn enabled(level: ConsoleLevel): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

**参数**：level 要查询的等级。

**返回值**：是否启用。

### 示例：使用示例

```el
import { ConsoleLevel } from "el:console/"
let active = console.enabled(ConsoleLevel.Info)
```

## ConsoleFacade.capture {#api-e6bf6c1b6908518cacea}

源码：`src/stdlib/console/facade.el:557` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L557)

在临时控制台目标中执行回调，返回结果和捕获的记录。

```el-signature
fn capture(work, latePolicy: ConsoleLatePolicy = ConsoleLatePolicy.Forward, maxRecords: Number | nil_t = nil)
```

**参数**：work 无参回调。

**参数**：latePolicy 捕获结束后迟到记录的处理策略。

**参数**：maxRecords 可选的记录数量上限。

**返回值**：包含 result 和 output 的对象。

**失败与异常**：回调或捕获缓冲操作失败时传播异常。

### 示例：使用示例

```el
let captured = console.capture(() => console.stdout.writeLine("ready"))
console.stdout.write(captured.output.text())
```

## console {#api-b4ac6973d3d99a3bab2a}

源码：`src/stdlib/console/facade.el:570` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/facade.el#L570)

默认控制台对象，类型为 ConsoleFacade；标准库入口通过 prelude 提供此绑定。

```el-signature
export const console = ConsoleFacade()
```

**类型**：[`ConsoleFacade`](facade.md#api-b279f598543f0f517e5b)

**注意**：也可从 el:console/ 显式导入；stdout 和 stderr 是 ConsolePort，等级成员是 ConsoleLevelPort。

### 示例：写入标准输出

```el
console.stdout.writeLine("hello")
```

```text
hello
```
