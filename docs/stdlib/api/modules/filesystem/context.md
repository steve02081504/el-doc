# filesystem/context.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/filesystem.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 逻辑文件系统上下文 {#api-83bbece1c5bb5ce67a94}

源码：`src/stdlib/filesystem/context.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/context.el#L1)

管理当前执行上下文中的逻辑文件系统提供者注册表、工作目录和作用域切换。

## currentFileSystemContext {#api-2298014a44c851c6debc}

源码：`src/stdlib/filesystem/context.el:82` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/context.el#L82)

返回当前生效的逻辑文件系统上下文；若处于模拟挂载中则返回对应挂载上下文。

```el-signature
export fn currentFileSystemContext(): FileSystemContext
```

**返回类型**：[`FileSystemContext`](../../types.md#api-c9a84e452371f1003179)

**返回值**：当前 `FileSystemContext`。

### 示例：读取当前逻辑文件系统上下文的工作目录

```el
import { currentFileSystemContext } from "el:filesystem/context.el"
let context = currentFileSystemContext()
console.stdout.writeLine(context.directory.identifier)
```

## withFileSystemContext {#api-b2e4e66c427cd5d7ee8f}

源码：`src/stdlib/filesystem/context.el:125` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/context.el#L125)

在指定逻辑文件系统上下文中执行回调 `work`，退出时无论成功或异常均恢复先前上下文。

```el-signature
export fn withFileSystemContext(context: FileSystemContext, work)
```

**参数**：context 本次作用域内启用的 `FileSystemContext`。

**参数**：work 要在目标上下文中执行的无参回调。

**返回值**：`work` 的返回值。

### 示例：在临时文件系统上下文中执行读取

```el
import { currentFileSystemContext, withFileSystemContext } from "el:filesystem/context.el"
let result = withFileSystemContext(currentFileSystemContext(), () => "ok")
console.stdout.writeLine(result)
```

```text
ok
```
