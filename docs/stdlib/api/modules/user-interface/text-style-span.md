# user-interface/text-style-span.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/user-interface.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 界面文本样式区间 {#api-1282c6f876ebe7acb58c}

源码：`src/stdlib/user-interface/text-style-span.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/text-style-span.el#L1)



## TextStyleSpan {#api-dccbb4a2ddbad7e58592}

源码：`src/stdlib/user-interface/text-style-span.el:12` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/text-style-span.el#L12)

为文本的半开区间指定样式角色。起点从 0 开始，终点不包含在区间内。

```el-signature
@assign(mode: "copy") export class TextStyleSpan
```

### 示例：为前两个字符指定代码样式

```el
import { TextStyleSpan } from "el:user-interface/"
let span = TextStyleSpan(0, 2, "code")
```
