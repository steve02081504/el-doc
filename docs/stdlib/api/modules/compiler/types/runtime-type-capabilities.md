# compiler/types/runtime-type-capabilities.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/compiler.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 运行期类型执行路径选择与目标能力编译期定位诊断 {#api-390d1a7518d45ebb8ba2}

源码：`src/stdlib/compiler/types/runtime-type-capabilities.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/compiler/types/runtime-type-capabilities.el#L1)

区分“已知工厂接收新运行期实参”（无 JIT 目标通过预编译共享代码 + 运行期描述符即可完整支持）
与“运行期加载未知新源码/动态 JIT/动态外部 ABI”（需要相应目标能力），
并在目标缺失所需执行路径时发射带精确源码位置与可行替代方案的编译期诊断。
