# multimedia/video/matroska.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/multimedia.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 标准 Matroska / WebM 容器 {#api-e95f78d803c87d6b1097}

源码：`src/stdlib/multimedia/video/matroska.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/matroska.el#L1)

提供标准 EBML/Matroska v4（.mkv / .webm）的解析、封包、解封与流式写入。

## MatroskaTrackInfo {#api-ccd0a8ff303e6ce94cd7}

源码：`src/stdlib/multimedia/video/matroska.el:150` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/matroska.el#L150)

描述标准 Matroska / WebM 容器中的一条轨道元数据。

```el-signature
export @assign(mode: "copy") class MatroskaTrackInfo
```

### 示例：遍历轨道编码

```el
// @external container: MatroskaContainer
import { MatroskaTrackInfo } from "el:multimedia/video/matroska.el"
for (let item: MatroskaTrackInfo in container.tracks) console.stdout.writeLine(item.codecId)
```

## MatroskaPacket {#api-bb5675d64638252d025a}

源码：`src/stdlib/multimedia/video/matroska.el:194` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/matroska.el#L194)

表示从 Matroska Cluster 的 SimpleBlock 或 BlockGroup 中提取出的媒体包。

```el-signature
export @assign(mode: "copy") class MatroskaPacket
```

### 示例：查看各数据包的轨道号

```el
// @external container: MatroskaContainer
import { MatroskaPacket } from "el:multimedia/video/matroska.el"
for (let item: MatroskaPacket in container.packets) console.stdout.writeLine(item.trackNumber)
```

## MatroskaContainer {#api-242b6ced70e20e0a43bd}

源码：`src/stdlib/multimedia/video/matroska.el:216` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/matroska.el#L216)

表示解析完成的标准 Matroska / WebM 容器元数据、轨道表和媒体包列表。

```el-signature
export @assign(mode: "copy") class MatroskaContainer
```

### 示例：读取容器标题

```el
// @external bytes: Number[]
import { MatroskaContainer, parseMatroskaContainer } from "el:multimedia/video/matroska.el"
let container: MatroskaContainer = parseMatroskaContainer(bytes)
let title = container.title
```

## parseMatroskaContainer {#api-d4f133887377b6da1dfa}

源码：`src/stdlib/multimedia/video/matroska.el:342` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/matroska.el#L342)

解析标准 Matroska / WebM 容器字节序列，提取 Info、Tracks 与 Cluster 中的媒体包。

```el-signature
export fn parseMatroskaContainer(borrow bytes: Buffer | BufferSlice | Number[], limits: ImageLimits = ImageLimits()): MatroskaContainer
```

**返回类型**：[`MatroskaContainer`](matroska.md#api-242b6ced70e20e0a43bd)

### 示例：读取容器标题

```el
// @external bytes: Number[]
import { parseMatroskaContainer, MatroskaContainer } from "el:multimedia/video/matroska.el"
let container: MatroskaContainer = parseMatroskaContainer(bytes)
let title = container.title
```

## encodeStandardMkv {#api-8f7243776fc104e64198}

源码：`src/stdlib/multimedia/video/matroska.el:577` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/matroska.el#L577)

编码标准 Matroska v4（.mkv）字节序列：视频使用 V_MJPEG，音频使用 A_PCM/INT/LIT（16-bit），并附带 Cues 索引。

```el-signature
export fn encodeStandardMkv(mode: CameraOptions, frames: VideoFrame[], encoding: ImageEncodeOptions = ImageEncodeOptions(), audio: PcmAudio | nil_t = nil, title: Text = ""): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：将视频帧编码到内存

```el
// @external mode: CameraOptions, frames: VideoFrame[]
import { encodeStandardMkv } from "el:multimedia/video/matroska.el"
let bytes = encodeStandardMkv(mode, frames)
```

## decodeStandardMkv {#api-43814210760ecc0fef3d}

源码：`src/stdlib/multimedia/video/matroska.el:656` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/matroska.el#L656)

解码标准 Matroska / WebM 容器中的 V_MJPEG 视频轨和可选 A_PCM/INT/LIT 16-bit 音轨。

```el-signature
export fn decodeStandardMkv(borrow bytes: Buffer | BufferSlice | Number[], limits: ImageLimits = ImageLimits()): MkvVideo
```

**返回类型**：[`MkvVideo`](digit-mkv.md#api-f0b4fb79e188894e8859)

### 示例：从内存解码视频

```el
// @external bytes: Number[]
import { decodeStandardMkv } from "el:multimedia/video/matroska.el"
let video = decodeStandardMkv(bytes)
```

## readStandardMkv {#api-bb0fcd22e7b1e85c2543}

源码：`src/stdlib/multimedia/video/matroska.el:740` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/matroska.el#L740)

从磁盘读取并解码标准 Matroska / WebM 文件。

```el-signature
export fn readStandardMkv(path: Path, limits: ImageLimits = ImageLimits()): MkvVideo
```

**返回类型**：[`MkvVideo`](digit-mkv.md#api-f0b4fb79e188894e8859)

### 示例：从文件读取视频

```el
// @external path: Path
import { readStandardMkv } from "el:multimedia/video/matroska.el"
let video = readStandardMkv(path)
```

## writeStandardMkv {#api-1f007e0a2b1a9362f7b3}

源码：`src/stdlib/multimedia/video/matroska.el:752` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/matroska.el#L752)

将视频帧与可选音频编码并写入标准 Matroska（.mkv）文件。

```el-signature
export fn writeStandardMkv(path: Path, mode: CameraOptions, frames: VideoFrame[], encoding: ImageEncodeOptions = ImageEncodeOptions(), audio: PcmAudio | nil_t = nil, title: Text = "")
```

### 示例：将视频帧写入文件

```el
// @external path: Path, mode: CameraOptions, frames: VideoFrame[]
import { writeStandardMkv } from "el:multimedia/video/matroska.el"
writeStandardMkv(path, mode, frames)
```

## MatroskaWriter {#api-10e50ae0e1c296aa3e93}

源码：`src/stdlib/multimedia/video/matroska.el:768` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/matroska.el#L768)

增量流式写入标准 Matroska v4（.mkv）文件，支持 V_MJPEG 视频和可选 A_PCM/INT/LIT 音轨；关闭时写出 Cues 并回填 Segment 大小与时长。

```el-signature
export @assign(mode: "shared") @destruct(mode: "scope") class MatroskaWriter
```

### 示例：写入一帧图像

```el
// @external path: Path, mode: CameraOptions, image: RgbaImage
import { MatroskaWriter } from "el:multimedia/video/matroska.el"
let writer = MatroskaWriter(path, mode)
writer.append(image)
writer.close()
```
