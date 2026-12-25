# operating-system/paths/path-info.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/operating-system.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 原生路径信息 {#api-4ebd532bac03b81c4efb}

源码：`src/stdlib/operating-system/paths/path-info.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/paths/path-info.el#L1)



## PathKind {#api-4b2a7ce0e49d0dc8cd6c}

源码：`src/stdlib/operating-system/paths/path-info.el:11` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/paths/path-info.el#L11)

原生路径的条目类型：普通文件、目录、链接、其他。

```el-signature
export enum PathKind
```

### 示例：区分当前工作目录的路径类型

```el
import { nativeCurrentDirectory, pathInfo, PathKind } from "el:operating-system/paths/index.el"
let info = pathInfo(nativeCurrentDirectory())
if (info isnot nil_t) console.stdout.writeLine(info.kind == PathKind.Directory)
```
