# desktop-automation/dialog-model.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/desktop-automation.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 桌面提示状态和文件选择模式 {#api-4d3191e64114246d9275}

源码：`src/stdlib/desktop-automation/dialog-model.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/desktop-automation/dialog-model.el#L1)



## DesktopFileDialogMode {#api-0cea57697e4efa0049ab}

源码：`src/stdlib/desktop-automation/dialog-model.el:11` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/desktop-automation/dialog-model.el#L11)

指定桌面对话框用于打开文件、选择保存路径或选择目录。依次使用 `OpenFile`、`SaveFile` 和 `Directory`。

```el-signature
export enum DesktopFileDialogMode
```

### 示例：选择导出目录

```el
import { chooseDesktopPaths, DesktopFileDialogMode } from "el:desktop-automation/"
let folders = chooseDesktopPaths("选择导出目录", DesktopFileDialogMode.Directory)
```
