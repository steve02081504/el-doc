# console/target.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/console.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [ConsoleTarget.acceptText](#api-013b5f2fb691d685bab9)

## 控制台目标 {#api-0c0b401309ac53b35438}

源码：`src/stdlib/console/target.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/target.el#L1)

定义控制台输入和输出的接收目标。

## ConsoleTarget.acceptText {#api-013b5f2fb691d685bab9}

源码：`src/stdlib/console/target.el:65` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/target.el#L65)

逐段接纳普通文本。记录目标保留 Data 记录、时间戳和通道，纯字节流可直接完成最终投影。

```el-signature
virtual fn acceptText(text: Text, channel: ConsoleChannel): nil_t
```

**返回类型**：[`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

**参数**：text 本次接纳的文本，允许为空。

**参数**：channel 逻辑输出通道。

### 示例：通过当前目标交付一段文本

```el
currentConsoleTarget().acceptText("ready", stdoutChannel)
```

## currentConsoleTarget {#api-789610037c54b1d74f7b}

源码：`src/stdlib/console/target.el:215` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/target.el#L215)

返回当前接收控制台输出的目标。没有另设目标时返回默认流目标。

```el-signature
export fn currentConsoleTarget(): ConsoleTarget
```

**返回类型**：[`ConsoleTarget`](../../types.md#api-91b715a17fc6decc29e8)

### 示例：向当前目标交付标准输出文本

```el
import { currentConsoleTarget, stdoutChannel } from "el:console/"
let target = currentConsoleTarget()
target.acceptText("ready", stdoutChannel)
```
