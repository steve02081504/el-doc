# operating-system/files/low-level.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/operating-system.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 原生文件字节读写 {#api-8b4172060d6a2fa3e9ad}

源码：`src/stdlib/operating-system/files/low-level.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/files/low-level.el#L1)



## readBytes {#api-6edb667411b181c55dec}

源码：`src/stdlib/operating-system/files/low-level.el:18` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/files/low-level.el#L18)

从原生 Path 一次读出全部可寻址单元。相对路径按宿主进程的工作目录解析；可指定大小上限。

```el-signature
export fn readBytes(reference: Path, maximumSize: FileSize | nil_t = nil): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：读取本地文件内容

```el
import { Path } from "el:operating-system/paths/index.el"
import { readBytes } from "el:operating-system/files/low-level.el"
let content = readBytes(Path("data.bin"), FileSize.fromAddressUnits(1024))
```
