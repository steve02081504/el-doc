# text/graphemes.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/text.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 扩展字素簇 {#api-5ec1a1cfa3a8d7626476}

源码：`src/stdlib/text/graphemes.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/graphemes.el#L1)

为文本光标和选择范围提供按 Unicode 标量计数的字素边界。

## graphemeBoundaries {#api-06b9d4571e066066be40}

源码：`src/stdlib/text/graphemes.el:51` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/text/graphemes.el#L51)

找出扩展字素簇的边界。组合重音与前面的字母同属一个字素簇。

```el-signature
export fn graphemeBoundaries(text: Text): Number[]
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)[]

**参数**：text 要分割的文本。

**返回值**：按 Unicode 标量计数的递增偏移，包含 `0` 和文本末尾。空文本返回 `@[0]`。

### 示例：计算光标可停留的位置

```el
import { graphemeBoundaries } from "el:text/graphemes.el"
let offsets = graphemeBoundaries("a\u{301}b")
console.stdout.writeLine(offsets[0], ", ", offsets[1], ", ", offsets[2])
```

```text
0, 2, 3
```
