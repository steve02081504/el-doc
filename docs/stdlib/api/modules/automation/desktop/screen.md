# automation/desktop/screen.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/automation.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## desktop-automation/screen {#api-99acea3eadc603becf0d}

源码：`src/stdlib/automation/desktop/screen.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/automation/desktop/screen.el#L1)

捕获桌面矩形区域为拥有像素资源的帧，并提供帧内坐标到桌面坐标的换算。
`captureScreen` 的原点须为整数、宽高须为正整数；使用完 `DesktopFrame` 后应调用 `close()` 释放图像资源。

## captureScreen {#api-d4374ac8d0fc72d2883a}

源码：`src/stdlib/automation/desktop/screen.el:65` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/automation/desktop/screen.el#L65)

捕获以桌面坐标为原点的矩形区域。原点须为有限整数，宽高须为正整数；具体坐标与尺寸上限由平台后端按原生接口约束校验，平台不支持时抛出 `DesktopError(Unsupported)`。

```el-signature
export fn captureScreen(origin: DesktopPoint, width: Number, height: Number): DesktopFrame
```

**返回类型**：[`DesktopFrame`](../../../types.md#api-866e2f436a0b68027850)

**参数**：origin 捕获矩形左上角的桌面坐标。

**参数**：width 捕获宽度，正整数。

**参数**：height 捕获高度，正整数。

**返回值**：帧对象；其图像资源由帧拥有，完成使用后调用 `close()`。

### 示例：捕获屏幕左上角 640×480 区域

```el
let frame = captureScreen(DesktopPoint(0, 0), 640, 480)
try {
	let image = frame.image
	// 在帧打开期间使用图像。
} finally { frame.close() }
```
