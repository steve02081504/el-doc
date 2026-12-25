# compiler/types/runtime-type-identity.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/compiler.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 运行期类型规范身份与去重 {#api-40847ab98c758e7ea6bd}

源码：`src/stdlib/compiler/types/runtime-type-identity.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/compiler/types/runtime-type-identity.el#L1)

实现与 GEN-7 静态类型工厂身份统一的四元组规范身份、直接返回已有类型保身份、
拒绝隐式快照与可变捕获、线程安全去重表以及支持含环元数据图的标记清除回收。
