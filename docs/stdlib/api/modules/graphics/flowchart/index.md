# graphics/flowchart/index.el

本页由源码注释生成；示例未运行验证。

[库分类](../../../categories/graphics.md) · [模块索引](../../../modules.md) · [符号索引](../../../symbols.md)

## 有向流程图 {#api-72aef97a18a7005270b2}

源码：`src/stdlib/graphics/flowchart/index.el:1` · [在 GitHub 查看源码](https://github.com/steve02081504/el/blob/master/src/stdlib/graphics/flowchart/index.el#L1)

节点和边各自按源码首次出现顺序编号，从零开始。布局、绘制与导航共享同一张图，显示文字不参与身份判断。
传入去掉块头与公共缩进的正文。解析后可将行内对象附在 FlowLabel.metadata 上，测量与绘制时使用同一份排版结果。
更改语言、字体或可用宽度时重新测量并布局。更改图结构后重新创建导航和视图。

:el
	import { parseFlowchart, layoutFlowchart, flowScene, flowOutline, FlowNavigator } from "el:graphics/flowchart/"
	let graph = parseFlowchart("开始 -> 判断 -> 完成\n判断 -> 开始 | 重试")
	let scene = flowScene(layoutFlowchart(graph))
	let outline = flowOutline(graph)
	let navigation = FlowNavigator(graph)
