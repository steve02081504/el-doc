# compiler/types/runtime-type-execution.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/compiler.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 运行期类型执行路径：预编译共享代码、JIT 特化与解释执行 {#api-00d924bd30a082aaa407}

源码：`src/stdlib/compiler/types/runtime-type-execution.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/compiler/types/runtime-type-execution.el#L1)

实现运行期生成类型的三条运行期执行路径并保持完全一致的语义：
1. 预编译共享代码 + 运行期类型描述符（零 JIT 依赖，适用于 iOS/Wasm/AOT-only 目标）；
2. JIT 特化路径（按规范身份键缓存、支持描述符回收失效、仅在策略允许时显式回退共享路径，绝不伪造 JIT 执行）；
3. 解释执行路径（接入 EIR 解释器操作派发与受检执行限制，与共享/JIT 路径语义等价）。
