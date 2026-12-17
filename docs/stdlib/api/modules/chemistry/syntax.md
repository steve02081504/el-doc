# chemistry/syntax.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/chemistry.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 化学子语法 {#api-b5640dd31e8df04019ae}

源码：`src/stdlib/chemistry/syntax.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/chemistry/syntax.el#L1)

提供编译期展开的 `molecule { ... }` 与 `formula { ... }` 子语法，
在编译期直接生成强类型 `MolecularStructure` 与 `FormulaGroup[]` 构造表达式，运行期零字符串解析。
