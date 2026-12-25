# errors/error.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/errors.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 基础错误 {#api-4194fe8f99de2f238f75}

源码：`src/stdlib/errors/error.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/errors/error.el#L1)

提供基础诊断错误、源码跨度诊断及状态错误类型。

## SourceSpan {#api-89290b4f71d314de12f3}

源码：`src/stdlib/errors/error.el:14` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/errors/error.el#L14)

表示源码位置跨度；行号与列号从 1 起算，列按 Unicode 标量计，结束位置为半开区间。

```el-signature
export @assign(mode: "copy") class SourceSpan
```

### 示例：构造源码跨度

```el
let span = SourceSpan.at("main.el", 1, 5, 3)
```

## Error {#api-f8d67201610919a9342d}

源码：`src/stdlib/errors/error.el:42` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/errors/error.el#L42)

标准库错误基类，保存诊断键、参数、详情、原因和栈；复制与重抛保留构造时捕获的栈。

```el-signature
export @throwable @assign(mode: "copy") class Error
```

### 示例：用法

```el
let error = Error("error.range")
let key = error.diagnosticKey
```

## DiagnosticError {#api-ac7d6e4fcc53d514732c}

源码：`src/stdlib/errors/error.el:109` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/errors/error.el#L109)

携带源码跨度、修复建议与参考链接的诊断错误基类，供编译期、求值与解析诊断共享。

```el-signature
export @assign(mode: "copy") class DiagnosticError extends Error
```

### 示例：用法

```el
let error = DiagnosticError("error.compile_detail", span: SourceSpan.at("main.el", 1, 1, 4))
```

## StateError {#api-25ffa202d772fa517e70}

源码：`src/stdlib/errors/error.el:140` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/errors/error.el#L140)

表示操作所需状态不满足的错误，使用给定诊断键和可选参数、详情、原因。

```el-signature
export @assign(mode: "copy") class StateError extends Error
```

### 示例：用法

```el
let error = StateError("stdlib.state.invalid")
```
