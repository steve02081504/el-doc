# automation/desktop/vision.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/automation.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## desktop-automation/vision {#api-e08ae0e485b16c60796e}

源码：`src/stdlib/automation/desktop/vision.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/automation/desktop/vision.el#L1)

在 RGBA 图像上读取像素、裁剪、比较颜色和搜索模板图像；返回坐标相对于输入图像左上角。
模板搜索按行优先扫描；图像资源由调用方提供，访问像素时借用其缓冲区。

## imagePixel {#api-a0eff716122a2db5bb63}

源码：`src/stdlib/automation/desktop/vision.el:187` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/automation/desktop/vision.el#L187)

读取图像中指定整数坐标的 RGBA 像素；越界或非整数坐标会因范围校验失败。

```el-signature
export fn imagePixel(image: RgbaImage, x: Number, y: Number): ScreenPixel
```

**返回类型**：[`ScreenPixel`](../../../types.md#api-00319808ede9171561d4)

**参数**：image 要读取的 RGBA 图像。

**参数**：x 从左侧起算的像素列，范围为 `0..image.width-1`。

**参数**：y 从顶部起算的像素行，范围为 `0..image.height-1`。

**返回值**：包含 0..255 通道值的 `ScreenPixel`。

### 示例：读取图像左上角像素

```el
// @external image: RgbaImage
let pixel = imagePixel(image, 0, 0)
```
