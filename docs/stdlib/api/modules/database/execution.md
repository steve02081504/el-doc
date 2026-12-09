# database/execution.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/database.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 数据库执行资源 {#api-5e5658efa2e1c4957297}

源码：`src/stdlib/database/execution.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/execution.el#L1)

管理查询执行的工作池、分批大小、内存预算及溢写资源。

## DbExecution {#api-eaecb7ad725daafcc211}

源码：`src/stdlib/database/execution.el:160` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/execution.el#L160)

一次执行的资源上下文。配置工作线程数量、默认批大小及内存预算，用完后调用 close。

```el-signature
export @assign(mode: "shared")
class DbExecution
```

### 示例：关闭一个不创建工作池的执行上下文

```el
import { DbExecution } from "el:database/execution.el"
let execution = DbExecution(0, 32)
try { console.stdout.writeLine(execution.batchSize) }
finally { execution.close() }
```
