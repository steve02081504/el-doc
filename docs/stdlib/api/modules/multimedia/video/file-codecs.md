# multimedia/video/file-codecs.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/multimedia.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 视频文件格式对象 {#api-d7f91ff88307cb0007e2}

源码：`src/stdlib/multimedia/video/file-codecs.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/file-codecs.el#L1)

为通用文件读写构造 AVI 与 MKV 格式配置。

## VideoFileEncodeOptions {#api-9190ebabc018c9c068c7}

源码：`src/stdlib/multimedia/video/file-codecs.el:34` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/file-codecs.el#L34)

通用视频文件编码选项，用于 formats.AVI / formats.StandardAVI / formats.MKV / formats.StandardMKV。

```el-signature
export @assign(mode: "copy") class VideoFileEncodeOptions
```

### 示例：用法

```el
let options = VideoFileEncodeOptions(radix: 2)
```

## VideoFileDecodeOptions {#api-27f0344795491d6c801f}

源码：`src/stdlib/multimedia/video/file-codecs.el:49` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/file-codecs.el#L49)

通用视频文件解码选项，提供基数选择与解码资源预算。

```el-signature
export @assign(mode: "copy") class VideoFileDecodeOptions
```

### 示例：用法

```el
let options = VideoFileDecodeOptions()
```

## nativeAviFileCodec {#api-6caf757f2c5aa1798f69}

源码：`src/stdlib/multimedia/video/file-codecs.el:69` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/file-codecs.el#L69)

创建读写均使用所选数位配置的 AVI 文件格式对象。

```el-signature
export fn nativeAviFileCodec(decoding: VideoFileDecodeOptions = VideoFileDecodeOptions())
```

### 示例：用法

```el
let format = nativeAviFileCodec()
```

## standardAviFileCodec {#api-6f81be7eeced712b6c7a}

源码：`src/stdlib/multimedia/video/file-codecs.el:95` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/file-codecs.el#L95)

显式创建使用标准 RIFF/AVI（MJPEG + 可选 PCM16）协议的文件格式对象。

```el-signature
export fn standardAviFileCodec(decoding: VideoFileDecodeOptions = VideoFileDecodeOptions())
```

### 示例：用法

```el
let format = standardAviFileCodec()
```

## nativeMkvFileCodec {#api-a3e10cca19d2950962b5}

源码：`src/stdlib/multimedia/video/file-codecs.el:120` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/file-codecs.el#L120)

创建读写均使用所选数位配置的 MKV 文件格式对象。

```el-signature
export fn nativeMkvFileCodec(decoding: VideoFileDecodeOptions = VideoFileDecodeOptions())
```

### 示例：用法

```el
let format = nativeMkvFileCodec()
```

## standardMkvFileCodec {#api-483479c90e8b7d5eda8d}

源码：`src/stdlib/multimedia/video/file-codecs.el:145` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/file-codecs.el#L145)

显式创建使用标准 Matroska/EBML（MJPEG + 可选 PCM16）协议的文件格式对象。

```el-signature
export fn standardMkvFileCodec(decoding: VideoFileDecodeOptions = VideoFileDecodeOptions())
```

### 示例：用法

```el
let format = standardMkvFileCodec()
```
