# database/engine.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/database.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [DbCommitReceipt.requireCommitted](#api-7792c2d0d61ae0607f4c)

## database/engine {#api-ad83373421b22cbf7008}

源码：`src/stdlib/database/engine.el:2` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/engine.el#L2)

提供持久数据库引擎的打开入口、引擎选项及事务/读取会话管理。
示例：`let db = openDatabase(Path("/data/app"), DbEngineOptions())`；普通打开会遵守恢复围栏并使用目录中的持久状态。

## DbEngineOptions {#api-a519c385d5e1dcf7f447}

源码：`src/stdlib/database/engine.el:47` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/engine.el#L47)

配置数据库目录、存储与日志、节点/目录标识、扫描边界、复制身份及显式恢复行为。
可选的 `journal` 是借用的持久事务日志；引擎不会关闭它。`restore_resume` 仅供显式恢复入口使用，普通打开仍拒绝带恢复围栏的目录。

```el-signature
export class DbEngineOptions
```

**参数**：changes 要覆盖的选项字段；未指定字段使用默认值。

### 示例：设置节点身份并打开目录

```el
let options = DbEngineOptions(@{ node: "node-a" })
let db = openDatabase(Path("/var/lib/app"), options)
```

## DbCommitReceipt {#api-4c7416ad3becfa0dca22}

源码：`src/stdlib/database/engine.el:101` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/engine.el#L101)

保存提交结果、请求令牌与事务身份。未知结果的回执仍可用原请求令牌查询或恢复。
`detail` 在读取时呈现保留的诊断，也可提供调用方给出的文本。

```el-signature
export class DbCommitReceipt
```

### 示例：判断提交是否已确认

```el
// @external writeSession: DbWriteSession
let transactionReceipt: DbCommitReceipt = writeSession.commit()
let committed = transactionReceipt.confirmed()
```

## DbCommitReceipt.requireCommitted {#api-7792c2d0d61ae0607f4c}

源码：`src/stdlib/database/engine.el:135` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/engine.el#L135)

取得已确认的提交回执，才能使用其中的提交编号。

```el-signature
fn requireCommitted(): DbCommitReceipt
```

**返回类型**：[`DbCommitReceipt`](engine.md#api-4c7416ad3becfa0dca22)

**返回值**：已确认的回执。

**失败与异常**：回执未确认时抛出 `UnknownCommitError`，保留请求令牌及已有的诊断和原因。

### 示例：读取已确认的提交编号

```el
// @external writeSession: DbWriteSession
let transactionReceipt: DbCommitReceipt = writeSession.commit()
let commit = transactionReceipt.requireCommitted().commit
```

## openDatabase {#api-e5ea93b339773da61f63}

源码：`src/stdlib/database/engine.el:1241` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/database/engine.el#L1241)

打开指定原生路径的数据库目录并构造引擎；目录及持久状态由引擎使用，已存在的不完整恢复目标会按选项拒绝。

```el-signature
export fn openDatabase(directory: Path, options: DbEngineOptions = DbEngineOptions()): DatabaseEngine
```

**返回类型**：[`DatabaseEngine`](../../types.md#api-108a100299f4ad577de0)

**参数**：directory 数据库目录路径。

**参数**：options 引擎选项；默认使用 `DbEngineOptions()`。

**返回值**：已打开的数据库引擎，调用方应在会话结束后关闭它。

### 示例：打开默认配置的数据库

```el
let db = openDatabase(Path("/var/lib/app"))
```
