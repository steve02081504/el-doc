# desktop-automation/file-dialog.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/desktop-automation.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 桌面文件选择 {#api-241b336cb50d4416e25c}

源码：`src/stdlib/desktop-automation/file-dialog.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/desktop-automation/file-dialog.el#L1)

打开宿主的文件或目录选择框，并返回用户选中的原生路径。

## chooseDesktopPaths {#api-bbbfd14284ae6b25746f}

源码：`src/stdlib/desktop-automation/file-dialog.el:27` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/desktop-automation/file-dialog.el#L27)

返回用户选定的本机绝对路径。取消返回空数组，保存只选择路径。
multiple 适用于打开文件。

```el-signature
export fn chooseDesktopPaths(title: Text, mode: DesktopFileDialogMode, multiple: Bool = f): Path[]
```

**返回类型**：[`Path`](../operating-system/paths/path.md#api-c0394889c4c86e2384bc)[]

### 示例：打开文件选择框

```el
import { chooseDesktopPaths, DesktopFileDialogMode } from "el:desktop-automation/"
let selected = chooseDesktopPaths("打开文件", DesktopFileDialogMode.OpenFile)
```
