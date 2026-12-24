# multimedia/video/digit-mkv.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/multimedia.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 数位 MKV {#api-3b5cac7e2b17bc6b5bae}

源码：`src/stdlib/multimedia/video/digit-mkv.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/digit-mkv.el#L1)

按任意目标基数保存带时间、标题与可选音轨的数位视频。

## MkvVideo {#api-f0b4fb79e188894e8859}

源码：`src/stdlib/multimedia/video/digit-mkv.el:109` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/digit-mkv.el#L109)

保存解码出的 MKV 模式、视频帧、可选音轨与标题。关闭视频会关闭它拥有的帧与音频。

```el-signature
export @assign(mode: "shared") class MkvVideo
```

### 示例：用法

```el
// @external data: Number[]
let video = decodeMkv(data)
let frames = video.frames.count
```

## MkvInfo {#api-9c5a7334ec4563c5ce2f}

源码：`src/stdlib/multimedia/video/digit-mkv.el:138` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/digit-mkv.el#L138)

描述数位 MKV 记录的模式、帧数、是否包含音轨以及标题。

```el-signature
export @assign(mode: "copy") class MkvInfo
```

### 示例：查询帧数

```el
// @external bytes: Number[], radix: Number, addressDigits: Number
import { MkvInfo, inspectDigitMkv } from "el:multimedia/video/digit-mkv.el"
let info: MkvInfo = inspectDigitMkv(bytes, radix, addressDigits)
let count = info.frameCount
```

## encodeDigitMkv {#api-02b0c213f485974f6635}

源码：`src/stdlib/multimedia/video/digit-mkv.el:159` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/digit-mkv.el#L159)

在指定基数与地址宽度下编码数位 MKV，保留准确帧率、时间戳、可选 PCM16 音轨与标题。

```el-signature
export fn encodeDigitMkv(mode: CameraOptions, frames: VideoFrame[], radix: Number, addressDigits: Number, audio: PcmAudio | nil_t = nil, title: Text = ""): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：将视频帧编码到内存

```el
// @external mode: CameraOptions, frames: VideoFrame[], radix: Number, addressDigits: Number
import { encodeDigitMkv } from "el:multimedia/video/digit-mkv.el"
let bytes = encodeDigitMkv(mode, frames, radix, addressDigits)
```

## decodeDigitMkv {#api-40f19a23ae9d2b590ae0}

源码：`src/stdlib/multimedia/video/digit-mkv.el:182` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/digit-mkv.el#L182)

在指定基数与地址宽度下解码数位 MKV；返回值拥有解码出的帧与音频。

```el-signature
export fn decodeDigitMkv(data: Buffer | BufferSlice | Number[], radix: Number, addressDigits: Number, limits: ImageLimits = ImageLimits()): MkvVideo
```

**返回类型**：[`MkvVideo`](digit-mkv.md#api-f0b4fb79e188894e8859)

### 示例：从内存解码视频

```el
// @external bytes: Number[], radix: Number, addressDigits: Number
import { decodeDigitMkv } from "el:multimedia/video/digit-mkv.el"
let video = decodeDigitMkv(bytes, radix, addressDigits)
```

## inspectDigitMkv {#api-0815ea687b0dd0cf47f0}

源码：`src/stdlib/multimedia/video/digit-mkv.el:265` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/digit-mkv.el#L265)

校验并检查数位 MKV 记录的元数据与帧数，不分配像素或音频样本缓冲区。

```el-signature
export fn inspectDigitMkv(data: Buffer | BufferSlice | Number[], radix: Number, addressDigits: Number, limits: ImageLimits = ImageLimits()): MkvInfo
```

**返回类型**：[`MkvInfo`](digit-mkv.md#api-9c5a7334ec4563c5ce2f)

### 示例：查询帧数

```el
// @external bytes: Number[], radix: Number, addressDigits: Number
import { inspectDigitMkv, MkvInfo } from "el:multimedia/video/digit-mkv.el"
let info: MkvInfo = inspectDigitMkv(bytes, radix, addressDigits)
let count = info.frameCount
```

## MkvWriter {#api-d73d499648119c93521e}

源码：`src/stdlib/multimedia/video/digit-mkv.el:325` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/digit-mkv.el#L325)

增量写入无损 RGBA 与可选 PCM16 音轨的数位 MKV。未提供时间戳时由帧索引与帧率推导。

```el-signature
export @assign(mode: "shared") @destruct(mode: "scope") class MkvWriter
```

### 示例：用法

```el
// @external image: RgbaImage
import { Path } from "el:operating-system/paths/"
let writer = MkvWriter(Path("clip.mkv"), CameraOptions(image.width, image.height))
writer.append(image)
```

## encodeMkv {#api-990831d908e62c91646c}

源码：`src/stdlib/multimedia/video/digit-mkv.el:386` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/digit-mkv.el#L386)

编码数位 MKV，保留准确帧率、各帧时间戳、RGBA 样本、可选音轨与标题。

```el-signature
export fn encodeMkv(mode: CameraOptions, frames: VideoFrame[], radix: Number | nil_t = nil, audio: PcmAudio | nil_t = nil, title: Text = ""): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：将视频帧编码到内存

```el
// @external mode: CameraOptions, frames: VideoFrame[]
import { encodeMkv } from "el:multimedia/video/digit-mkv.el"
let bytes = encodeMkv(mode, frames)
```

## decodeMkv {#api-f5efad8fe309ffde4721}

源码：`src/stdlib/multimedia/video/digit-mkv.el:397` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/digit-mkv.el#L397)

按所选数位配置解码 MKV；返回值拥有解码出的帧与音频。

```el-signature
export fn decodeMkv(data: Number[], radix: Number | nil_t = nil, limits: ImageLimits = ImageLimits()): MkvVideo
```

**返回类型**：[`MkvVideo`](digit-mkv.md#api-f0b4fb79e188894e8859)

### 示例：从内存解码视频

```el
// @external bytes: Number[]
import { decodeMkv } from "el:multimedia/video/digit-mkv.el"
let video = decodeMkv(bytes)
```

## readMkv {#api-ddb00466a4910e3c9522}

源码：`src/stdlib/multimedia/video/digit-mkv.el:408` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/digit-mkv.el#L408)

按所选的基数配置读取数位 MKV 文件。

```el-signature
export fn readMkv(path: Path, radix: Number | nil_t = nil, limits: ImageLimits = ImageLimits()): MkvVideo
```

**返回类型**：[`MkvVideo`](digit-mkv.md#api-f0b4fb79e188894e8859)

### 示例：从文件读取视频

```el
// @external path: Path
import { readMkv } from "el:multimedia/video/digit-mkv.el"
let video = readMkv(path)
```

## writeMkv {#api-6fa4cff586a783b4d51b}

源码：`src/stdlib/multimedia/video/digit-mkv.el:421` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/digit-mkv.el#L421)

将帧与可选音频按给定模式增量写入数位 MKV 文件。

```el-signature
export fn writeMkv(path: Path, mode: CameraOptions, frames: VideoFrame[], encoding: ImageEncodeOptions = ImageEncodeOptions(), audio: PcmAudio | nil_t = nil, title: Text = "")
```

### 示例：将视频帧写入文件

```el
// @external path: Path, mode: CameraOptions, frames: VideoFrame[]
import { writeMkv } from "el:multimedia/video/digit-mkv.el"
writeMkv(path, mode, frames)
```
