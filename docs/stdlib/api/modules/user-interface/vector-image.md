# user-interface/vector-image.el

本页由源码注释生成；示例未运行验证。

[库分类](../../categories/user-interface.md) · [模块索引](../../modules.md) · [符号索引](../../symbols.md)

## 成员总览

- [VectorImage.shapeHit](#api-a4ca29b2523db529ab7f)

## 矢量图像控件 {#api-a4532e8d7533b963c710}

源码：`src/stdlib/user-interface/vector-image.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/vector-image.el#L1)

将 EVG 图像用于界面布局和绘制，可按可见形状响应指针。

## VectorImage {#api-c39caff1431c05e625fa}

源码：`src/stdlib/user-interface/vector-image.el:36` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/vector-image.el#L36)

在界面中呈现 EVG 图像，初始宽高取自图像的视口。

```el-signature
@assign(mode: "shared")
export class VectorImage extends Definition
```

### 示例：用现有 EVG 创建控件

```el
// @external vectorArtwork: Evg
import { VectorImage } from "el:user-interface/"
let pictureWidget: VectorImage = VectorImage(vectorArtwork)
```

## VectorImage.shapeHit {#api-a4ca29b2523db529ab7f}

源码：`src/stdlib/user-interface/vector-image.el:58` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/user-interface/vector-image.el#L58)

启用后，指针只命中可见路径的填充或描边，并遵守裁剪和变换。

```el-signature
get shapeHit(): Bool
```

**返回类型**：[`Bool`](../language/values.md#api-3f0af31783849ef30c6e)

### 示例：让透明区域透过指针

```el
pictureWidget.shapeHit = t
```
