# operating-system/files/copy.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/operating-system.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 原生文件复制 {#api-0fa72ed8b0ac14dee248}

源码：`src/stdlib/operating-system/files/copy.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/files/copy.el#L1)

复制宿主文件。

## copyFile {#api-d21dd8765a558ff52f67}

源码：`src/stdlib/operating-system/files/copy.el:53` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/files/copy.el#L53)

按宿主路径复制文件，返回完整写入的字节数。打开、读取、写入或关闭失败时抛出异常。

```el-signature
export @discardable fn copyFile(source: Path, target: Path): Number
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)

### 示例：复制报告，并打印已写入的字节数

```el
import { copyFile } from "el:operating-system/files/copy.el"
import { Path } from "el:operating-system/paths/index.el"
let copied = copyFile(Path("report.txt"), Path("report-copy.txt"))
console.stdout.writeLine(copied)
```
