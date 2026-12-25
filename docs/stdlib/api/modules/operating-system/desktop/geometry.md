# operating-system/desktop/geometry.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/operating-system.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## desktop-automation/geometry {#api-74d31771e5fd76ae8a1f}

源码：`src/stdlib/operating-system/desktop/geometry.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/desktop/geometry.el#L1)

定义桌面坐标系中的二维点与矩形值类型。
`DesktopPoint` 使用桌面坐标，x 向右、y 向下；坐标是否落在屏幕范围内由具体操作或后端决定。

## DesktopPoint {#api-6bbdac3e9fc4b5fadfe9}

源码：`src/stdlib/operating-system/desktop/geometry.el:15` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/operating-system/desktop/geometry.el#L15)

表示桌面坐标或相对位移的二维数值对。该值本身不裁剪到屏幕范围。

```el-signature
export @assign(mode: "copy") class DesktopPoint
```

**参数**：x 水平坐标或位移。

**参数**：y 垂直坐标或位移。

### 示例：创建屏幕位置

```el
let point = DesktopPoint(640, 360)
```
