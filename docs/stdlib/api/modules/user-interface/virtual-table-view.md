# user-interface/virtual-table-view.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/user-interface.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 虚拟表格视图 {#api-5ebef1bf61d851e0d94a}

源码：`src/stdlib/user-interface/virtual-table-view.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/virtual-table-view.el#L1)

把可见的表格行和单元格挂载到单个窗口。

## VirtualTableView {#api-ea6b42054fe4ffa351d7}

源码：`src/stdlib/user-interface/virtual-table-view.el:55` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/virtual-table-view.el#L55)

可挂载且尺寸显式的表格。
每个可见行与单元格只有一个定义；预取只创建数据页。
将此视图附着到单个窗口出现实例上。

```el-signature
export @assign(mode: "shared") class VirtualTableView
```

### 示例：给已有视口分配视图尺寸并加入界面树

```el
// @external parent: Definition, viewport: VirtualTableViewport
import { Definition, VirtualTableView, VirtualTableViewport, appendChild } from "el:user-interface/"
let table = VirtualTableView(viewport, 640, 360)
appendChild(parent, "results", table.root)
```
