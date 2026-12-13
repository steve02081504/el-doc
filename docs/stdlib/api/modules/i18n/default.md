# i18n/default.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/i18n.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 默认翻译服务 {#api-473f4afb3c4bde8f5b16}

源码：`src/stdlib/i18n/default.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/i18n/default.el#L1)

提供共享的国际化入口。

## i18n {#api-489a2f58b063ce8bd1c2}

源码：`src/stdlib/i18n/default.el:12` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/i18n/default.el#L12)

默认的本地化服务，导入方共享组件和语言偏好。独立会话可以构造自己的 `I18n`。

```el-signature
export const i18n = I18n()
```

**类型**：[`I18n`](components.md#api-8e3c55212f41124e7e33)

### 示例：在模块中导入共享服务

```el
import { i18n } from "el:i18n"
```

参见：[i18n/components::I18n](components.md#api-8e3c55212f41124e7e33)
