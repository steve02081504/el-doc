# units/decimal-scale.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/units.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 英文数值倍率 {#api-cd3946a4a48f09d8107a}

源码：`src/stdlib/units/decimal-scale.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/decimal-scale.el#L1)

常见十进制倍率后缀直接产生精确 Number，不创建有量纲的值。

## DecimalScaleLiteral {#api-c7ef35ede82edf97e2a6}

源码：`src/stdlib/units/decimal-scale.el:17` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/units/decimal-scale.el#L17)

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

```text
100000000
```
