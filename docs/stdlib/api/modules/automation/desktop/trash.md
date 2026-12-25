# automation/desktop/trash.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/automation.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 桌面回收站 {#api-012b1a471efb7969e66f}

源码：`src/stdlib/automation/desktop/trash.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/automation/desktop/trash.el#L1)

通过宿主系统移动、清空或枚举回收站条目。

## listDesktopTrash {#api-90517017d22df722f92c}

源码：`src/stdlib/automation/desktop/trash.el:56` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/automation/desktop/trash.el#L56)

返回 Linux 桌面回收站当前直接条目的 URI。后端可能复用 URI。

```el-signature
export fn listDesktopTrash(): Text[]
```

**返回类型**：[`Text`](../../text/text.md#api-6116e54b075df026a90a)[]

### 示例：读取 Linux 回收站的条目

```el
import { listDesktopTrash } from "el:automation/desktop/"
let entryUris = listDesktopTrash()
```
