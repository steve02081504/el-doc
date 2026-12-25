# compiler/types/runtime-type-equality.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/compiler.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 受检运行期类型相等、守卫消除与显式 unsafe 入口 {#api-7f29b5ab456ce1cf008c}

源码：`src/stdlib/compiler/types/runtime-type-equality.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/compiler/types/runtime-type-equality.el#L1)

实现运行期类型相等的三态判定（静态已证相等/静态已证不等/静态未知）、
运行期 `TypeError` 保护（无部分写入或所有权破坏）、控制流守卫消除、
显式 `unsafe` 免检入口、常量传播不将可捕获运行期 `TypeError` 变为编译错误，
以及证明内核 K 的相等证据要求。
