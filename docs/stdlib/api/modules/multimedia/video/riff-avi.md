# multimedia/video/riff-avi.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/multimedia.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## RIFF AVI 视频 {#api-70454588c16c1382b319}

源码：`src/stdlib/multimedia/video/riff-avi.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/riff-avi.el#L1)

读取和写入 RIFF 容器中的 AVI 视频与音频数据。

## encodeRiffAvi {#api-cf0fc129ffd14d1b6282}

源码：`src/stdlib/multimedia/video/riff-avi.el:251` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/riff-avi.el#L251)

将 AviVideo 编码为标准 RIFF/AVI（MJPEG + 可选 PCM16）字节序列。

```el-signature
export fn encodeRiffAvi(borrow video: AviVideo, encoding: ImageEncodeOptions = ImageEncodeOptions()): Number[]
```

**返回类型**：[`Number`](../../number/number.md#api-3cc24d3ef702e8652fb4)[]

### 示例：用法

```el
// @external video: AviVideo
let bytes = encodeRiffAvi(video)
```

## writeRiffAvi {#api-e4dd487a5c4b4d019076}

源码：`src/stdlib/multimedia/video/riff-avi.el:359` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/video/riff-avi.el#L359)

将 AviVideo 编码并写入标准 RIFF/AVI 文件。

```el-signature
export fn writeRiffAvi(path: Path, borrow video: AviVideo, encoding: ImageEncodeOptions = ImageEncodeOptions())
```

### 示例：用法

```el
// @external video: AviVideo
import { Path } from "el:operating-system/paths/"
writeRiffAvi(Path("clip.avi"), video)
```
