# console/target.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/console.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [ConsoleTarget.acceptText](#api-013b5f2fb691d685bab9)

## 控制台目标 {#api-0c0b401309ac53b35438}

源码：`src/stdlib/console/target.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/target.el#L1)

定义控制台输入和输出的接收目标。

## ConsoleTarget.acceptText {#api-013b5f2fb691d685bab9}

源码：`src/stdlib/console/target.el:55` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/console/target.el#L55)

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
