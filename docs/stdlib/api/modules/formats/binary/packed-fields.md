# formats/binary/packed-fields.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/formats.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 按列数位字段运算 {#api-163fd5008a1ab9978751}

源码：`src/stdlib/formats/binary/packed-fields.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/formats/binary/packed-fields.el#L1)

提供基数无关的逐列数位组合运算（最小、最大、模加、模减）与固定八位组字段便捷包装。
当格式基数与目标 `Word6` 的原生表示基数一致时，分块使用 EIR `dit.*` 原语；其余基数走通用精确数位路径。
