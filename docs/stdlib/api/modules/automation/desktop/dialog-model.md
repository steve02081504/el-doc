# automation/desktop/dialog-model.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/automation.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 桌面提示状态和文件选择模式 {#api-61f65b18640662b7065f}

源码：`src/stdlib/automation/desktop/dialog-model.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/automation/desktop/dialog-model.el#L1)



## DesktopFileDialogMode {#api-f43fb048a4b560e422f2}

源码：`src/stdlib/automation/desktop/dialog-model.el:11` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/automation/desktop/dialog-model.el#L11)

指定桌面对话框用于打开文件、选择保存路径或选择目录。依次使用 `OpenFile`、`SaveFile` 和 `Directory`。

```el-signature
export enum DesktopFileDialogMode
```

### 示例：选择导出目录

```el
import { chooseDesktopPaths, DesktopFileDialogMode } from "el:automation/desktop/"
let folders = chooseDesktopPaths("选择导出目录", DesktopFileDialogMode.Directory)
```
