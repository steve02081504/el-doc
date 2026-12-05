# collections/sorting/errors.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/collections.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 排序错误 {#api-c3ae35daafd92f535c9a}

源码：`src/stdlib/collections/sorting/errors.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sorting/errors.el#L1)

提供排序操作报告的错误类型。

## ManualSortClosed {#api-9ab7be0dd5138b1347c5}

源码：`src/stdlib/collections/sorting/errors.el:14` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/collections/sorting/errors.el#L14)

人工排序窗口在排序完成前关闭。

```el-signature
export @assign(mode: "copy") class ManualSortClosed extends Error
```

### 示例：识别人工排序提前结束

```el
import { ManualSortClosed } from "el:collections/sorting/errors.el"
let error = ManualSortClosed()
let cancelled = error is ManualSortClosed
```
