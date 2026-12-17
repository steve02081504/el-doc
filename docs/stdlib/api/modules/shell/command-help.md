# shell/command-help.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/shell.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## Shell 命令帮助 {#api-b63d5ca4a34af19f316e}

源码：`src/stdlib/shell/command-help.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/shell/command-help.el#L1)

用选定语言渲染脚本和工具公开的参数合同。

## shellCommandHelp {#api-7d16cc1e2d5ec5db9ace}

源码：`src/stdlib/shell/command-help.el:159` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/shell/command-help.el#L159)

渲染公开的 argv 合同，而不调用所描述的命令。

```el-signature
export fn shellCommandHelp(definition: CommandDefinition, program: Text, locale: Text = "en-US"): Text
```

**返回类型**：[`Text`](../text/text.md#api-6116e54b075df026a90a)

### 示例：用简体中文渲染脚本的命令帮助

```el
import { shellCommandHeader } from "el:shell/command-header.el"
import { shellCommandHelp } from "el:shell/command-help.el"
let source = "/* @command @{ \"name\":\"report\" } */"
let definition = shellCommandHeader(source) ? throw CodedFailure("MissingCommandDefinition", key: "toolDiagnostics.codedMissingCommandDefinition")
console.stdout.writeLine(shellCommandHelp(definition, "report", "zh-CN"))
```
