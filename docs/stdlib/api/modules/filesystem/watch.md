# filesystem/watch.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/filesystem.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 原生文件与目录变更通知 {#api-0fe863be5f45295afa65}

源码：`src/stdlib/filesystem/watch.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/watch.el#L1)



## FileWatcher {#api-84c897f8754d0ba968f3}

源码：`src/stdlib/filesystem/watch.el:39` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/watch.el#L39)

单消费者会话。poll 取一批事件，listen 在当前活动内串行分发，回调可调用 close 停止。

```el-signature
export @assign(mode: "shared") class FileWatcher
```

### 示例：观察文件后关闭会话

```el
import { FileWatcher, watch } from "el:filesystem/watch.el"
let watcher: FileWatcher = watch("file:./src")
watcher.close()
```

## watch {#api-1a7757ee88a542ed7229}

源码：`src/stdlib/filesystem/watch.el:126` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/filesystem/watch.el#L126)

订阅已存在的文件或目录。单文件按父目录中的名称跟踪，支持原子替换。

```el-signature
export fn watch(reference: Path, recursive: Bool = f): FileWatcher
```

**返回类型**：[`FileWatcher`](watch.md#api-84c897f8754d0ba968f3)

### 示例：观察目录

```el
import { watch } from "el:filesystem/"
let changes = watch("file:./src", recursive: t)
try { changes.listen(fn(event) { console.stdout.writeLine(event.name) }) }
finally { changes.close() }
```
