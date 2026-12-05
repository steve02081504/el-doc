# user-interface/virtual-table-viewport.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/user-interface.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 虚拟表格视口 {#api-42baba90fcec72eeb6ef}

源码：`src/stdlib/user-interface/virtual-table-viewport.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/virtual-table-viewport.el#L1)

在事件线程管理虚拟表格的选择、分页和缓存。

## VirtualTableViewport {#api-41e85ea490239e223299}

源码：`src/stdlib/user-interface/virtual-table-viewport.el:129` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/virtual-table-viewport.el#L129)

事件线程控制器。
源码回调通过 EventTasks 运行，并获得协作式取消。
缓存预算统计当前可见范围与预取范围之外的页。

```el-signature
export @assign(mode: "shared") class VirtualTableViewport
```

### 示例：使用应用的事件任务加载一个表格快照

```el
// @external tasks: EventTasks
import { EventTasks } from "el:concurrency/events/tasks.el"
import { TableAxisItem, VirtualTableViewport, arrayTableSource } from "el:user-interface/"
let source = arrayTableSource("v1", @[TableAxisItem("row", "汇总")], @[TableAxisItem("total", "总数")], @[@["72"]])
let viewport = VirtualTableViewport(source, tasks)
viewport.refresh()
```
