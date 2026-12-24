# graphics/plots/index.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/graphics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 成员总览

- [Figure.axis](#api-a0ab54cd34a79111132b)
- [Figure.image](#api-05f4dfef014a883b90ed)
- [Figure.saveAs](#api-5827c21545f7afe86a52)
- [Figure.show](#api-f8da8e4d08474a501002)

## 数值绘图 {#api-0072837f4ccf6b725f73}

源码：`src/stdlib/graphics/plots/index.el:10` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/graphics/plots/index.el#L10)

将浮点张量转换为线图场景，支持多格式导出和桌面窗口。

## Figure {#api-daf4fb6b08acdf355a69}

源码：`src/stdlib/graphics/plots/index.el:30` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/graphics/plots/index.el#L30)

持有由不可变数据快照生成的绘图场景。

```el-signature
export @assign(mode: "shared") class Figure
```

### 示例：绘制并保存一张曲线图

```el
// @external xs: Tensor<element: WorkingFloat>, ys: Tensor<element: WorkingFloat>
import { formats } from "el:formats/"
let figure = plot(xs, ys)
let svg = figure.image(640, 480)
figure.saveAs(formats.SVG, "curve.svg")
```

## Figure.axis {#api-a0ab54cd34a79111132b}

源码：`src/stdlib/graphics/plots/index.el:36` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/graphics/plots/index.el#L36)

可直接配置标题、坐标轴标签、图例、缩放范围的绘图场景对象。

```el-signature
let axis: Axis
```

**类型**：[`Axis`](scene.md#api-cb6510f18b0f5b284d67)

### 示例：设置图标题（figure 是已有的 Figure）

```el
figure.axis.title = "二次曲线"
```

## Figure.image {#api-05f4dfef014a883b90ed}

源码：`src/stdlib/graphics/plots/index.el:46` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/graphics/plots/index.el#L46)

将当前坐标场景渲染为 SVG 文本；不打开窗口。

```el-signature
fn image(width: Number = 900, height: Number = 600): Text
```

**返回类型**：[`Text`](../../text/text.md#api-6116e54b075df026a90a)

**参数**：width SVG 画布宽度，默认 900。

**参数**：height SVG 画布高度，默认 600。

**返回值**：SVG 文本。

### 示例：导出 SVG 字符串（figure 是已有的 Figure）

```el
let svg = figure.image(640, 480)
```

## Figure.saveAs {#api-5827c21545f7afe86a52}

源码：`src/stdlib/graphics/plots/index.el:56` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/graphics/plots/index.el#L56)

使用选定的编解码器渲染并写出图表，支持无头环境。

```el-signature
fn saveAs(codec, path, options = @{})
```

**参数**：codec 格式对象，例如 formats.SVG 或 formats.PNG。

**参数**：path 目标文件路径。

**参数**：options 可省略的配置对象，含画布尺寸、字体和格式特有选项。

### 示例：保存默认尺寸 SVG（figure 是已有的 Figure）

```el
import { formats } from "el:formats/"
figure.saveAs(formats.SVG, "curve.svg")
```

## Figure.show {#api-f8da8e4d08474a501002}

源码：`src/stdlib/graphics/plots/index.el:63` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/graphics/plots/index.el#L63)

在可用的桌面显示环境中打开图表窗口并阻塞到窗口关闭。

```el-signature
fn show()
```

**失败与异常**：当前平台没有可用绘图窗口或显示操作失败时抛出错误。

### 示例：打开交互式图表（figure 是已有的 Figure）

```el
figure.show()
```

## PlotHost {#api-5f295492cd4341ff9541}

源码：`src/stdlib/graphics/plots/index.el:90` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/graphics/plots/index.el#L90)

管理多个非阻塞图表窗口，并提供集中轮询、运行与关闭生命周期。

```el-signature
export @assign(mode: "shared") class PlotHost
```

### 示例：在宿主中运行创建的图表

```el
// @external figure: Figure
let host = PlotHost()
discard(figure.showOwned(host))
host.run()
```

## plot {#api-99a112e21dc6a727ab6d}

源码：`src/stdlib/graphics/plots/index.el:143` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/graphics/plots/index.el#L143)

从 WorkingFloat 张量创建折线图；x 的行数须与 y 的行数相同，y 的每一列对应一条线。

```el-signature
export fn plot(x: Tensor<element: WorkingFloat>, y: Tensor<element: WorkingFloat>, keys: Text[] = @[], model: Text = ""): Figure
```

**返回类型**：[`Figure`](index.md#api-daf4fb6b08acdf355a69)

**参数**：x 每个样本的横坐标，可为单列张量。

**参数**：y 样本纵坐标矩阵，每列生成一条曲线。

**返回值**：可配置坐标轴并导出或显示的 Figure。

**失败与异常**：张量形状不匹配、数据无法绘制或坐标轴配置无效时抛出错误。

### 示例：绘制一条曲线并导出 SVG

```el
// @external xs: Tensor<element: WorkingFloat>, ys: Tensor<element: WorkingFloat>
let figure = plot(xs, ys)
let svg = figure.image(640, 480)
```

## scatter {#api-3155648e2c71502e56cf}

源码：`src/stdlib/graphics/plots/index.el:154` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/graphics/plots/index.el#L154)

用独立标记显示样本。可提供与输入行对应的源键和模型身份。

```el-signature
export fn scatter(x: Tensor<element: WorkingFloat>, y: Tensor<element: WorkingFloat>, keys: Text[] = @[], model: Text = ""): Figure
```

**返回类型**：[`Figure`](index.md#api-daf4fb6b08acdf355a69)

### 示例：将样本散点导出为 SVG

```el
// @external xs: Tensor<element: WorkingFloat>, ys: Tensor<element: WorkingFloat>
let figure = scatter(xs, ys)
let svg = figure.image(640, 480)
```
