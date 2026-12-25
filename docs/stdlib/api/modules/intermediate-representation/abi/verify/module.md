# intermediate-representation/abi/verify/module.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../../categories/intermediate-representation.md) · [模块索引](../../../../modules.md) · [符号索引](../../../../symbols.md)

## EIR ABI 函数体与模块声明校验 {#api-2f764eee89584cf7424c}

源码：`src/stdlib/intermediate-representation/abi/verify/module.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/intermediate-representation/abi/verify/module.el#L1)

负责源码位置链检查、函数控制流与 SSA 校验，以及支持按需扩展的模块级校验上下文。
