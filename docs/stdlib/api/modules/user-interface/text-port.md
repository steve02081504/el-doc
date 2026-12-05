# user-interface/text-port.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/user-interface.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [GuiWrite.reconnect](#api-b5174df885f359d28661)
- [GuiTextPort.constructor](#api-12e9e87edbf878a07322)
- [GuiTextPort.refreshSnapshot](#api-2d8f72bb55ab639d0c49)

## 界面文本端口 {#api-37125e9389cfecf819f3}

源码：`src/stdlib/user-interface/text-port.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/text-port.el#L1)

通过后端回执和单调递增的修订协调文本写入。

## GuiTextRevision {#api-8eb2b28ac0a41d96e063}

源码：`src/stdlib/user-interface/text-port.el:20` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/text-port.el#L20)

记录后端确认的文本及其修订号。修订号必须是非负整数。

```el-signature
export @assign(mode: "copy") class GuiTextRevision
```

### 示例：为初始文本建立第零版

```el
import { GuiTextRevision } from "el:user-interface/"
let initial = GuiTextRevision("草稿", 0)
```

## GuiWriteRejection {#api-567f05d28695f45e32a1}

源码：`src/stdlib/user-interface/text-port.el:40` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/text-port.el#L40)

记录后端拒绝文本写入的原因。

```el-signature
export @assign(mode: "copy") class GuiWriteRejection
```

### 示例：构造只读文档的拒绝回执

```el
import { GuiWriteRejection } from "el:user-interface/"
let rejection = GuiWriteRejection("文档为只读")
```

## GuiWrite {#api-04ac892ad434dc787acb}

源码：`src/stdlib/user-interface/text-port.el:68` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/text-port.el#L68)

跟踪一次文本写入的等待状态与后端回执。

```el-signature
export @assign(mode: "shared") class GuiWrite
```

### 示例：提交一个值并查看写入结果

```el
import { GuiTextPort, GuiTextRevision, GuiWrite, GuiWriteRejection } from "el:user-interface/"
let port = GuiTextPort(GuiTextRevision("", 0),
	fn(identity: Number, value: Text): GuiTextRevision | GuiWriteRejection {
		return GuiTextRevision(value, 1)
	},
	fn(work: fn(): nil_t): nil_t { return work() })
let write: GuiWrite = port.submit("准备就绪")
console.stdout.writeLine(write.receipt is GuiTextRevision)
```

## GuiWrite.reconnect {#api-b5174df885f359d28661}

源码：`src/stdlib/user-interface/text-port.el:100` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/text-port.el#L100)

等待结束后向后端查询原始操作。

```el-signature
fn reconnect(): nil_t
```

**返回类型**：[`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

### 示例：恢复传输后查询原操作的回执

```el
// @external remotePort: GuiTextPort
import { GuiTextPort, GuiWrite } from "el:user-interface/"
// remotePort 由连接管理器提供，并配置了后端回执查询。
let write: GuiWrite = remotePort.submit("准备就绪")
write.disconnect()
// 连接恢复后再执行查询。
write.reconnect()
```

## GuiTextPort {#api-561f0dd54bb2e2a2a8e4}

源码：`src/stdlib/user-interface/text-port.el:117` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/text-port.el#L117)

后端显式授予此端口。派发与投递由同一所有者调度，可延后到后续事件循环轮次。

```el-signature
export @assign(mode: "shared") class GuiTextPort
```

### 示例：使用同步的回显后端创建文本端口

```el
import { GuiTextPort, GuiTextRevision, GuiWriteRejection } from "el:user-interface/"
let port = GuiTextPort(GuiTextRevision("", 0),
	fn(identity: Number, value: Text): GuiTextRevision | GuiWriteRejection {
		return GuiTextRevision(value, 1)
	},
	fn(work: fn(): nil_t): nil_t { return work() })
```

## GuiTextPort.constructor {#api-12e9e87edbf878a07322}

源码：`src/stdlib/user-interface/text-port.el:146` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/text-port.el#L146)

queryReceipt 在后端拥有的记录中查找此端口的操作身份。
nil 使结果保持不变。
querySnapshot 在与提交回执相同的修订域中读取当前后端值。
nil 表示不可用。

```el-signature
constructor(initial: GuiTextRevision, dispatch: fn(Number, Text): GuiTextRevision | GuiWriteRejection, schedule: fn(fn(): nil_t): nil_t, deliver: (fn(fn(): nil_t): nil_t) | nil_t = nil, queryReceipt: (fn(Number): GuiTextRevision | GuiWriteRejection | nil_t) | nil_t = nil, querySnapshot: (fn(): GuiTextRevision | nil_t) | nil_t = nil)
```

**返回类型**：[`GuiTextRevision`](text-port.md#api-8eb2b28ac0a41d96e063) | [`GuiWriteRejection`](text-port.md#api-567f05d28695f45e32a1), schedule: `fn`(`fn`(): [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)): [`nil_t`](../language/values.md#api-86357ad50ef0535f6333), deliver: (`fn`(`fn`(): [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)): [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333) = `nil`, queryReceipt: (`fn`([`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)): [`GuiTextRevision`](text-port.md#api-8eb2b28ac0a41d96e063) | [`GuiWriteRejection`](text-port.md#api-567f05d28695f45e32a1) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333) = `nil`, querySnapshot: (`fn`(): [`GuiTextRevision`](text-port.md#api-8eb2b28ac0a41d96e063) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333) = `nil`)

未解析：`fn`、`nil`

### 示例：配置可在重新连接后读取的后端快照

```el
import { GuiTextPort, GuiTextRevision, GuiWriteRejection } from "el:user-interface/"
let snapshot = GuiTextRevision("", 0)
let port = GuiTextPort(snapshot,
	fn(identity: Number, value: Text): GuiTextRevision | GuiWriteRejection {
		snapshot = GuiTextRevision(value, snapshot.revision + 1)
		return snapshot
	},
	fn(work: fn(): nil_t): nil_t { return work() },
	querySnapshot: fn(): GuiTextRevision | nil_t { return snapshot })
```

## GuiTextPort.refreshSnapshot {#api-2d8f72bb55ab639d0c49}

源码：`src/stdlib/user-interface/text-port.el:206` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/text-port.el#L206)

传输重连后刷新已确认的值。
修订前进时返回 true。

```el-signature
fn refreshSnapshot(): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：读取确认过的最新快照

```el
import { GuiTextPort, GuiTextRevision, GuiWriteRejection } from "el:user-interface/"
let port: GuiTextPort = GuiTextPort(GuiTextRevision("", 0),
	fn(identity: Number, value: Text): GuiTextRevision | GuiWriteRejection {
		return GuiWriteRejection("只读")
	},
	fn(work: fn(): nil_t): nil_t { return work() },
	querySnapshot: fn(): GuiTextRevision | nil_t { return GuiTextRevision("后端值", 1) })
console.stdout.writeLine(port.refreshSnapshot())
```
