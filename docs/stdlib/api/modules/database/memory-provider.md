# database/memory-provider.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/database.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 内存关系提供者 {#api-bec8581cd07ba0d7120f}

源码：`src/stdlib/database/memory-provider.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/memory-provider.el#L1)

保存内存表并为数据库查询提供扫描、索引和快照。

## dbMemoryProvider {#api-c44505050f03ee1517a4}

源码：`src/stdlib/database/memory-provider.el:646` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/memory-provider.el#L646)

创建无表的可写内存关系提供者；写入仅保存在内存中。

```el-signature
export fn dbMemoryProvider(): DbMemoryProvider
```

**返回类型**：[`DbMemoryProvider`](../../types.md#api-b9439815415eec966cec)

### 示例：查看空提供者的快照编号

```el
import { dbMemoryProvider } from "el:database/memory-provider.el"
let provider = dbMemoryProvider()
try { console.stdout.writeLine(provider.snapshot()) }
finally { provider.close() }
```
