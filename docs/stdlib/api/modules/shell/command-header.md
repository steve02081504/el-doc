# shell/command-header.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/shell.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## Shell 命令元数据 {#api-8f5069e69f77538da03e}

源码：`src/stdlib/shell/command-header.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/shell/command-header.el#L1)

读取脚本和原生命令公开的参数与帮助描述。

## shellCommandHeader {#api-da2d539d89e33a4e4868}

源码：`src/stdlib/shell/command-header.el:47` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/shell/command-header.el#L47)

读取脚本开头的 `@command` 块注释并解析命令定义。

```el-signature
export fn shellCommandHeader(source: Text): CommandDefinition | nil_t
```

**返回类型**：[`CommandDefinition`](../../types.md#api-83ece724448e869ee3d7) | [`nil_t`](../language/values.md#api-86357ad50ef0535f6333)

**返回值**：命令定义。脚本头部没有标记时返回 `nil`。

**失败与异常**：已标记的注释未闭合、头部出现多个标记，或元数据无法解析为命令定义。

### 示例：从脚本文本中取出命令名

```el
import { shellCommandHeader } from "el:shell/command-header.el"
let source = "/* @command @{\"name\":\"report\",\"options\":[]} */\nlet body = 1"
let definition = shellCommandHeader(source) ? throw CodedFailure("MissingCommandDefinition", key: "toolDiagnostics.codedMissingCommandDefinition")
console.stdout.writeLine(definition.name)
```
```text
report
```
