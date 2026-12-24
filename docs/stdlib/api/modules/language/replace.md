# language/replace.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/language.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 替换可写位置的值 {#api-7f40cd0338530654a810}

源码：`src/stdlib/language/replace.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/replace.el#L1)



## replace {#api-b59b156d840575f80ec8}

源码：`src/stdlib/language/replace.el:32` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/language/replace.el#L32)

读取并保存可写位置的值，然后求右侧、普通赋值并返回保存的值。

```el-signature
@lint(using: registerReplace)
export syntax replace
```

### 示例：更新计数并取得旧值

```el
import { replace } from "el:language/replace.el"
let count = 3
let previous = replace(count, count + 1)
```
