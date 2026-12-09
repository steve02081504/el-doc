# quantities/decimal-scale.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/quantities.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 英文数值倍率 {#api-501fc65ab444b31af738}

源码：`src/stdlib/quantities/decimal-scale.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/quantities/decimal-scale.el#L1)

常见十进制倍率后缀直接产生精确 Number，不创建有量纲的值。

## DecimalScaleLiteral {#api-43692ab9b42ab5710c2d}

源码：`src/stdlib/quantities/decimal-scale.el:19` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/quantities/decimal-scale.el#L19)

接受一个十进制系数和一个小写英文倍率。结果是普通 Number。

```el-signature
@assign(mode: "copy")
@quantityLiteral(suffixes: @["thousand", "million", "billion", "trillion"])
export class DecimalScaleLiteral
```

### 示例：精确倍率

```el
let sampleCount: Number = 100million
console.stdout.writeLine(sampleCount)
```
预期标准输出：
```text
100000000
```
