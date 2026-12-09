# filesystem/location-bytes.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/filesystem.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 逻辑位置字节读写 {#api-3f90bf2811b459514bf6}

源码：`src/stdlib/filesystem/location-bytes.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/location-bytes.el#L1)



## readBytes {#api-2e411e00afa30f4739c1}

源码：`src/stdlib/filesystem/location-bytes.el:13` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/location-bytes.el#L13)

从逻辑位置一次读出全部可寻址单元。若给出大小上限，超限时报告错误，不返回截短的结果。

```el-signature
export fn readBytes(location: Location, maximumSize: FileSize | nil_t = nil): Number[]
```

**返回类型**：[`Number`](../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：读取逻辑文件位置的内容

```el
import { resolvePath } from "el:filesystem/paths.el"
import { readBytes } from "el:filesystem/location-bytes.el"
let content = readBytes(resolvePath("file:./data.bin"), FileSize.fromAddressUnits(1024))
```
