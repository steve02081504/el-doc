# multimedia/capture/model.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/multimedia.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [PcmAudio.sample](#api-8a550e9ca9ac7d948cde)
- [PcmAudio.setSample](#api-5d599038539e68d30f37)

## 音视频捕获模型 {#api-318c16b07ac1855df25d}

源码：`src/stdlib/multimedia/capture/model.el:11` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/capture/model.el#L11)

定义采集设备、音频格式以及供音频输入输出共用的 PCM 缓冲区。

## CameraOptions {#api-c7574ddcf4fa589db3f2}

源码：`src/stdlib/multimedia/capture/model.el:61` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/capture/model.el#L61)

请求指定宽高和有理帧率。采集设备按该配置协商。

```el-signature
export @assign(mode: "copy") class CameraOptions
```

### 示例：请求每秒三十帧

```el
import { CameraOptions } from "el:multimedia/capture/"
let mode = CameraOptions(640, 480, 30, 1)
```

## AudioFormat {#api-36f185417f0702feae38}

源码：`src/stdlib/multimedia/capture/model.el:90` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/capture/model.el#L90)

声明整数 PCM16 音频的采样率和声道数，并提供每帧字节数。

```el-signature
export @assign(mode: "copy") class AudioFormat
```

**参数**：sampleRate 每秒采样帧数，正整数。

**参数**：channels 正整数声道数。

**失败与异常**：参数超出支持范围时抛出 CaptureError。

### 示例：创建 48 kHz 立体声格式

```el
let format = AudioFormat(48000, 2)
```

## PcmAudio {#api-cb1ec5de04201d03778d}

源码：`src/stdlib/multimedia/capture/model.el:141` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/capture/model.el#L141)

拥有交错有符号 PCM16 小端样本的共享缓冲区，可按帧和声道读取或写入。

```el-signature
export @assign(mode: "shared") class PcmAudio
```

**参数**：frames 非负整数音频帧数。

**参数**：format PCM 音频格式。

**参数**：timestamp 非负有限时间戳。

**失败与异常**：帧数、时间戳或缓冲区状态无效时抛出 CaptureError。

### 示例：写入一个单声道样本（需调用方提供对象或绑定）

```el
let audio = PcmAudio(1, AudioFormat(24000, 1))
audio.setSample(0, 0, 12000)
```

## PcmAudio.sample {#api-8a550e9ca9ac7d948cde}

源码：`src/stdlib/multimedia/capture/model.el:175` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/capture/model.el#L175)

读取指定帧和声道的有符号 PCM16 整数样本。

```el-signature
fn sample(frame: Number, channel: Number = 0): MathInteger
```

**返回类型**：[`MathInteger`](../../number/integer-types.md#api-9379b280cab4d17da9b8)

**参数**：frame 零起始帧索引。

**参数**：channel 零起始声道索引，默认读取第一个声道。

**返回值**：范围 -32768 到 32767 的整数样本。

### 示例：读取第一个样本

```el
let value = audio.sample(0)
```

## PcmAudio.setSample {#api-5d599038539e68d30f37}

源码：`src/stdlib/multimedia/capture/model.el:194` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/multimedia/capture/model.el#L194)

设置指定帧和声道的有符号 PCM16 整数样本。

```el-signature
fn setSample(frame: Number, channel: Number, value: Number)
```

**参数**：frame 零起始帧索引。

**参数**：channel 零起始声道索引。

**参数**：value 范围 -32768 到 32767 的整数样本。

**失败与异常**：帧、声道或样本值越界，以及缓冲区已关闭时抛出错误。

### 示例：将第一个样本设为静音（需调用方提供对象或绑定）

```el
audio.setSample(0, 0, 0)
```
