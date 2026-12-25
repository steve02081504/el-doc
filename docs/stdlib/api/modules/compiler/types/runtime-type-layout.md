# compiler/types/runtime-type-layout.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/compiler.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 动态 sizeof/对齐、动态析构、跨 ABI 边界与布局环诊断 {#api-6e0829759386c5c70e46}

源码：`src/stdlib/compiler/types/runtime-type-layout.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/compiler/types/runtime-type-layout.el#L1)

基于目标进制与地址单元模型，通过运行期类型布局描述符查询动态 `sizeof`、对齐与字段偏移，
按逆构造序派发动态析构，校验跨静态/动态擦除/外部 C ABI 边界，并区分合法间接递归与非法直接布局环。
