# multimedia/image/codec.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/multimedia.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 图像编码接口 {#api-43ed239111585c1a03d8}

源码：`src/stdlib/multimedia/image/codec.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/image/codec.el#L1)

提供数位和标准图像编解码入口。

## digitRecordImageCodecSupport {#api-3a45bc2624edf99c7cb4}

源码：`src/stdlib/multimedia/image/codec.el:105` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/image/codec.el#L105)

报告所选图像格式的数位编码支持。

```el-signature
export fn digitRecordImageCodecSupport(format: ImageFormat): ImageCodecSupport
```

**返回类型**：[`ImageCodecSupport`](../../../types.md#api-08a4b9b8e60e2f9a025a)

### 示例：用法

```el
let support = digitRecordImageCodecSupport(ImageFormat.Png)
```

## detectDigitRecordImageFormat {#api-ad54257ba8ae10873366}

源码：`src/stdlib/multimedia/image/codec.el:116` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/image/codec.el#L116)

从头部识别 EL 数位图像的格式。

```el-signature
export fn detectDigitRecordImageFormat(data: Buffer | BufferSlice | Number[]): ImageFormat
```

**返回类型**：[`ImageFormat`](model.md#api-03af9bd9ab3a0721c70a)

### 示例：用法

```el
// @external data: Number[]
let format = detectDigitRecordImageFormat(data)
```

## inspectDigitRecordImage {#api-cab4c78985979fee7d35}

源码：`src/stdlib/multimedia/image/codec.el:124` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/image/codec.el#L124)

校验数位图像并返回格式、尺寸和帧数。

```el-signature
export fn inspectDigitRecordImage(data: Buffer | BufferSlice | Number[], options: ImageDecodeOptions = ImageDecodeOptions()): ImageInfo
```

**返回类型**：[`ImageInfo`](../../../types.md#api-e25ec990dc1cf12364ab)

### 示例：用法

```el
// @external data: Number[]
let info = inspectDigitRecordImage(data)
```

## decodeDigitRecordImage {#api-6de160606b51e04a73da}

源码：`src/stdlib/multimedia/image/codec.el:139` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/image/codec.el#L139)

按请求的基数配置读取数位图像，保留 RGBA8 通道值。

```el-signature
export fn decodeDigitRecordImage(data: Buffer | BufferSlice | Number[], options: ImageDecodeOptions = ImageDecodeOptions()): RgbaImage
```

**返回类型**：[`RgbaImage`](../../../types.md#api-747cff86c10f647bf741)

### 示例：用法

```el
// @external data: Number[]
let image = decodeDigitRecordImage(data)
```

## encodeDigitRecordImage {#api-07c130538ea46852eba0}

源码：`src/stdlib/multimedia/image/codec.el:150` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/image/codec.el#L150)

使用所选格式标识编码无损 RGBA8。基数缺省为目标数位基数。

```el-signature
export fn encodeDigitRecordImage(image: RgbaImage, format: ImageFormat, options: ImageEncodeOptions = ImageEncodeOptions()): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：用法

```el
// @external image: RgbaImage
let data = encodeDigitRecordImage(image, ImageFormat.Png)
```
